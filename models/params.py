from dataclasses import dataclass


@dataclass(frozen=True)
class ModelParams:
    """Model parameters for the rose flowering shoot carbon balance model."""

    # Respiration
    k_m: float = 0.01  # maintenance respiration coefficient (d^-1)
    k_g: float = 0.25  # growth respiration fraction of shoot photosynthesis

    # Leaf photosynthesis response
    a_max: float = 0.12          # max daily assimilation per unit leaf area (g C cm^-2 d^-1)
    k_par: float = 0.035         # light response curvature
    t_opt: float = 24.0          # optimum temperature (deg C)
    t_width: float = 10.0        # width of temperature response
    leaf_age_half: float = 18.0  # age at which age factor starts to drop strongly (days)
    leaf_age_slope: float = 0.18 # age decay steepness

    # Leaf structure
    leaf_area_per_g: float = 12.0  # cm^2 g^-1
    initial_leaf_age: float = 2.0  # days

    # Phenology
    t_bud_visible: int = 10
    t_last_leaf_unfold: int = 19
    t_leaf_growth_stop: int = 27
    total_days: int = 32

    # Base-to-shoot import calibration from article description
    import_early_fraction: float = 0.80
    import_late_fraction: float = 0.02
    import_base_scale: float = 0.35  # g C d^-1 scaling for base import
    other_base_source_factor: float = 0.80  # additional contribution from other base sources

    # Export from shoot to base
    export_max_fraction: float = 0.80

    # Leaf initiation schedule
    leaves_at_start: int = 3
    max_leaves: int = 10
    leaf_initiation_interval: float = 2.2  # days per new leaf during expansion period

    # Initial organ dry weights (g)
    initial_leaf_weight: float = 0.20
    initial_stem_weight: float = 0.40
    initial_flower_weight: float = 0.01


def default_params() -> ModelParams:
    return ModelParams()
