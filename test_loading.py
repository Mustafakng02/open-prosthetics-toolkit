
import pytest
from loading import calculate_load


def test_basic_load():
    assert calculate_load(700, 0.014) == pytest.approx(50000)


def test_double_force():
    assert calculate_load(1400, 0.014) == pytest.approx(100000)


def test_double_area():
    assert calculate_load(700, 0.028) == pytest.approx(25000)


def test_zero_force():
    assert calculate_load(0, 0.014) == 0


def test_zero_area():
    with pytest.raises(ValueError):
        calculate_load(700, 0)


def test_negative_area():
    with pytest.raises(ValueError):
        calculate_load(700, -0.014)


def test_invalid_input():
    with pytest.raises(ValueError):
        calculate_load(float("inf"), 0.014)
      
