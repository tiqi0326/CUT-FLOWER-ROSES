from __future__ import annotations

import math
from typing import Iterable, List, Sequence, Tuple

from .params import ModelParams
from .variables import DailyFluxes, SimulationResult, SimulationState


class RoseShootCarbonModel:
    """Dynamic carbon-balance model for a flowering rose shoot.

    The code follows the article's structure:
    environment -> leaf photosynthesis -> shoot photosynthesis ->
    respiration/translocation -> available carbon -> partitioning -> organ growth.
    """

    def __init__(self, params: ModelParams):
        self.params = params

    def initialize_state(self) -> SimulationState:
        p = self.params
        leaf_ages = [p.initial_leaf_age + i for i in range(p.leaves_at_start)]
        leaf_weight_each = p.initial_leaf_weight / max(1, p.leaves_at_start)
        leaf_areas = [leaf_weight_each * p.leaf_area_per_g for _ in leaf_ages]
        return SimulationState(
            day=0,
            leaf_weight=p.initial_leaf_weight,
            stem_weight=p.initial_stem_weight,
            flower_weight=p.initial_flower_weight,
            leaf_ages=leaf_ages,
            leaf_areas=leaf_areas,
        )

    def run(self, par_series: Sequence[float], temp_series: Sequence[float]) -> SimulationResult:
        if len(par_series) != len(temp_series):
            raise ValueError("par_series and temp_series must have the same length")

        state = self.initialize_state()
        states: List[SimulationState] = [self._copy_state(state)]
        fluxes: List[DailyFluxes] = []

        for day, (par, temp) in enumerate(zip(par_series, temp_series), start=1):
            state, day_flux = self.step(state, par=par, temp=temp, day=day)
            fluxes.append(day_flux)
            states.append(self._copy_state(state))

        return SimulationResult(states=states, fluxes=fluxes)

    def step(self, state: SimulationState, par: float, temp: float, day: int) -> Tuple[SimulationState, DailyFluxes]:
        self._update_leaf_structure(state, day)

        p_shoot = self._compute_shoot_photosynthesis(state, par, temp)
        t_up = self._compute_import_from_base(day)
        t_down = self._compute_export_to_base(day, p_shoot)
        r_m = self.params.k_m * state.total_weight
        r_g = self.params.k_g * p_shoot
        c_avail = p_shoot + t_up - t_down - r_m - r_g

        pc_l, pc_s, pc_f = self._partition_coefficients(day)
        d_leaf = pc_l * c_avail
        d_stem = pc_s * c_avail
        d_flower = pc_f * c_avail

        state.leaf_weight = max(0.0, state.leaf_weight + d_leaf)
        state.stem_weight = max(0.0, state.stem_weight + d_stem)
        state.flower_weight = max(0.0, state.flower_weight + d_flower)
        state.day = day

        self._redistribute_leaf_area(state)
        self._age_leaves(state)

        flux = DailyFluxes(
            day=day,
            p_shoot=p_shoot,
            t_up=t_up,
            t_down=t_down,
            r_m=r_m,
            r_g=r_g,
            c_avail=c_avail,
            pc_l=pc_l,
            pc_s=pc_s,
            pc_f=pc_f,
            d_leaf=d_leaf,
            d_stem=d_stem,
            d_flower=d_flower,
        )
        return state, flux

    def _compute_shoot_photosynthesis(self, state: SimulationState, par: float, temp: float) -> float:
        total = 0.0
        for i, (age, area) in enumerate(zip(state.leaf_ages, state.leaf_areas)):
            intercepted = self._intercepted_par(par, i)
            a_i = self._leaf_assimilation(intercepted, temp, age)
            total += a_i * area
        return max(0.0, total)

    def _leaf_assimilation(self, par_i: float, temp: float, age: float) -> float:
        p = self.params
        light_factor = 1.0 - math.exp(-p.k_par * max(par_i, 0.0))
        temp_factor = math.exp(-((temp - p.t_opt) / p.t_width) ** 2)
        age_factor = 1.0 / (1.0 + math.exp(p.leaf_age_slope * (age - p.leaf_age_half)))
        return p.a_max * light_factor * temp_factor * age_factor

    def _intercepted_par(self, par: float, leaf_index: int) -> float:
        shade_factor = 0.88 ** leaf_index
        return par * shade_factor

    def _compute_import_from_base(self, day: int) -> float:
        p = self.params
        d1 = 5.0
        d2 = 20.0
        if day <= d1:
            fraction = p.import_early_fraction
        elif day >= d2:
            fraction = p.import_late_fraction
        else:
            slope = (p.import_late_fraction - p.import_early_fraction) / (d2 - d1)
            fraction = p.import_early_fraction + slope * (day - d1)
        base_flow = p.import_base_scale * fraction
        return base_flow * (1.0 + p.other_base_source_factor)

    def _compute_export_to_base(self, day: int, p_shoot: float) -> float:
        p = self.params
        t1 = p.t_last_leaf_unfold
        t2 = p.t_leaf_growth_stop
        if day < t1:
            frac = 0.0
        elif day >= t2:
            frac = p.export_max_fraction
        else:
            frac = p.export_max_fraction * (day - t1) / max(1, (t2 - t1))
        return frac * p_shoot

    def _partition_coefficients(self, day: int) -> Tuple[float, float, float]:
        p = self.params
        if day < p.t_bud_visible:
            # Early phase: build leaves and stem
            pc_l = 0.18 + 0.05 * day
            pc_l = min(pc_l, 0.65)
            pc_f = 0.0
            pc_s = 1.0 - pc_l - pc_f
        elif day < p.t_last_leaf_unfold:
            # Mid phase: leaves high, flower beginning
            progress = (day - p.t_bud_visible) / max(1, (p.t_last_leaf_unfold - p.t_bud_visible))
            pc_l = 0.65 - 0.05 * progress
            pc_f = 0.02 + 0.06 * progress
            pc_s = 1.0 - pc_l - pc_f
        elif day < p.t_leaf_growth_stop:
            # Transition to flower sink dominance
            progress = (day - p.t_last_leaf_unfold) / max(1, (p.t_leaf_growth_stop - p.t_last_leaf_unfold))
            pc_l = 0.60 * (1.0 - progress)
            pc_f = 0.08 + 0.42 * progress
            pc_s = 1.0 - pc_l - pc_f
        else:
            # Late phase: flower dominates
            pc_l = 0.02
            pc_f = 0.75
            pc_s = 0.23

        total = pc_l + pc_s + pc_f
        return pc_l / total, pc_s / total, pc_f / total

    def _update_leaf_structure(self, state: SimulationState, day: int) -> None:
        p = self.params
        if day >= p.t_leaf_growth_stop:
            return
        expected_leaves = min(
            p.max_leaves,
            p.leaves_at_start + int(day / p.leaf_initiation_interval),
        )
        while len(state.leaf_ages) < expected_leaves:
            state.leaf_ages.append(0.0)
            state.leaf_areas.append(0.2 * p.leaf_area_per_g)

    def _redistribute_leaf_area(self, state: SimulationState) -> None:
        p = self.params
        total_area = state.leaf_weight * p.leaf_area_per_g
        n = max(1, len(state.leaf_areas))
        weights = [max(0.2, 1.0 - 0.03 * age) for age in state.leaf_ages]
        s = sum(weights)
        state.leaf_areas = [total_area * w / s for w in weights]

    def _age_leaves(self, state: SimulationState) -> None:
        state.leaf_ages = [age + 1.0 for age in state.leaf_ages]

    @staticmethod
    def _copy_state(state: SimulationState) -> SimulationState:
        return SimulationState(
            day=state.day,
            leaf_weight=state.leaf_weight,
            stem_weight=state.stem_weight,
            flower_weight=state.flower_weight,
            leaf_ages=list(state.leaf_ages),
            leaf_areas=list(state.leaf_areas),
        )
