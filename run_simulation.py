from __future__ import annotations

import csv
import math
from pathlib import Path

from models import RoseShootCarbonModel, default_params


def make_environment_series(days: int):
    par = []
    temp = []
    for d in range(days):
        par.append(16 + 4 * math.sin(2 * math.pi * d / 14.0) + 0.08 * d)
        temp.append(23 + 2.2 * math.sin(2 * math.pi * (d + 2) / 9.0))
    return par, temp


def save_csv(result, out_file: Path):
    with out_file.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "day", "leaf_weight", "stem_weight", "flower_weight", "total_weight",
            "p_shoot", "t_up", "t_down", "r_m", "r_g", "c_avail",
            "pc_l", "pc_s", "pc_f", "d_leaf", "d_stem", "d_flower"
        ])

        for state, flux in zip(result.states[1:], result.fluxes):
            writer.writerow([
                state.day,
                round(state.leaf_weight, 6),
                round(state.stem_weight, 6),
                round(state.flower_weight, 6),
                round(state.total_weight, 6),
                round(flux.p_shoot, 6),
                round(flux.t_up, 6),
                round(flux.t_down, 6),
                round(flux.r_m, 6),
                round(flux.r_g, 6),
                round(flux.c_avail, 6),
                round(flux.pc_l, 6),
                round(flux.pc_s, 6),
                round(flux.pc_f, 6),
                round(flux.d_leaf, 6),
                round(flux.d_stem, 6),
                round(flux.d_flower, 6),
            ])


if __name__ == "__main__":
    params = default_params()
    model = RoseShootCarbonModel(params)
    par, temp = make_environment_series(params.total_days)
    result = model.run(par, temp)

    out_dir = Path(__file__).resolve().parent
    out_csv = out_dir / "simulation_output.csv"
    save_csv(result, out_csv)

    final = result.states[-1]
    print("Simulation finished")
    print(f"Final leaf weight:   {final.leaf_weight:.3f} g")
    print(f"Final stem weight:   {final.stem_weight:.3f} g")
    print(f"Final flower weight: {final.flower_weight:.3f} g")
    print(f"CSV written to: {out_csv}")
