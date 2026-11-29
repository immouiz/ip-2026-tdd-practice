import math

STANDARD_GRAVITY = 9.80665


def delta_v(
    specific_impulse: float, initial_mass: float, final_mass: float
) -> float:
    if specific_impulse <= 0:
        raise ValueError(f"specific impulse must be positive, got {specific_impulse}")
    if final_mass <= 0:
        raise ValueError(f"final mass must be positive, got {final_mass}")
    if final_mass > initial_mass:
        raise ValueError(
            f"final mass {final_mass} cannot exceed initial mass {initial_mass}"
        )
    return specific_impulse * STANDARD_GRAVITY * math.log(initial_mass / final_mass)
