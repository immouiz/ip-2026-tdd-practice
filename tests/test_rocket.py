import math
from orbitcalc.rocket import delta_v

def test_delta_v_equals_exhaust_velocity_when_mass_ratio_is_e():
    assert delta_v(
        specific_impulse=300, initial_mass=math.e, final_mass=1
    ) == 300 * 9.80665