from profit_calculator import calc_dds
import pytest 

def test_calculator():
    assert calc_dds(gross_per_hour = 16.67, miles_per_hour=10, mpg=22
                     tank_cost=50, waiting_time=5, tank_gallons=12, delivery_time_min=12) == pytest.approx(10.67, abs=0.01)
