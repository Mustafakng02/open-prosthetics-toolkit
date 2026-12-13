
import pytest
from forces import calculate_resultant_force


def test_resultant_force_3_4_5():
    magnitude, angle = calculate_resultant_force(30, 40)

    assert magnitude == pytest.approx(50.0)
    assert angle == pytest.approx(53.1301, abs=0.001)


def test_zero_force():
    magnitude, angle = calculate_resultant_force(0, 0)

    assert magnitude == 0.0
    assert angle == 0.0


def test_negative_components():
    magnitude, angle = calculate_resultant_force(-30, -40)

    assert magnitude == pytest.approx(50.0)
    assert angle == pytest.approx(-126.8699, abs=0.001)


def test_invalid_input():
    with pytest.raises(ValueError):
        calculate_resultant_force(float("nan"), 40)
      
