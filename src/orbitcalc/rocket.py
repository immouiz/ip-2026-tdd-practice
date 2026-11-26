import math

def delta_v(specific_impulse, initial_mass, final_mass):
    return specific_impulse * 9.80665 * math.log(initial_mass / final_mass)