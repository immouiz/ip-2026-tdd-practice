import math


def delta_v(specific_impulse, initial_mass, final_mass):
    if specific_impulse <= 0:
        raise ValueError(f"specific impulse must be positive, got {specific_impulse}")
    if final_mass <= 0:
        raise ValueError(f"final mass must be positive, got {final_mass}")
    if final_mass > initial_mass:
        raise ValueError(
            f"final mass {final_mass} cannot exceed initial mass {initial_mass}"
        )
    return specific_impulse * 9.80665 * math.log(initial_mass / final_mass)
