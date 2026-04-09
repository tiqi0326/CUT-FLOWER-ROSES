from dataclasses import dataclass, field
from typing import List


@dataclass
class SimulationState:
    day: int
    leaf_weight: float
    stem_weight: float
    flower_weight: float
    leaf_ages: List[float] = field(default_factory=list)
    leaf_areas: List[float] = field(default_factory=list)

    @property
    def total_weight(self) -> float:
        return self.leaf_weight + self.stem_weight + self.flower_weight


@dataclass
class DailyFluxes:
    day: int
    p_shoot: float
    t_up: float
    t_down: float
    r_m: float
    r_g: float
    c_avail: float
    pc_l: float
    pc_s: float
    pc_f: float
    d_leaf: float
    d_stem: float
    d_flower: float


@dataclass
class SimulationResult:
    states: List[SimulationState]
    fluxes: List[DailyFluxes]
