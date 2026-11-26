import math
import pytest
from orbitcalc.rocket import delta_v

def test_delta_v_equals_exhaust_velocity_when_mass_ratio_is_e():
    assert delta_v(specific_impulse=300, initial_mass=math.e, final_mass=1) == pytest.approx(300 * 9.80665)
    
def test_delta_v_of_typical_upper_stage():
    assert delta_v(specific_impulse=300, initial_mass=1000, final_mass=500) == pytest.approx(2039.24, abs=0.01)

def test_delta_v_is_zero_when_no_propellant_is_burned():
    assert delta_v(specific_impulse=300, initial_mass=1000, final_mass=1000) == 0
