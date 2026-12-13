
import pytest
from cop import calculate_center_of_pressure


def test_basic_center_of_pressure():
    forces = [100, 200, 300]
    positions = [0.02, 0.05, 0.08]

    result = calculate_center_of_pressure(forces, positions)

    assert result == pytest.approx(0.06)


def test_equal_forces():
    forces = [100, 100]
    positions = [0.02, 0.08]

    result = calculate_center_of_pressure(forces, positions)

    assert result == pytest.approx(0.05)


def test_mismatched_lengths():
    with pytest.raises(ValueError):
        calculate_center_of_pressure([100, 200], [0.02])


def test_zero_total_force():
    with pytest.raises(ValueError):
        calculate_center_of_pressure([0, 0], [0.02, 0.08])


def test_invalid_input():
    with pytest.raises(ValueError):
        calculate_center_of_pressure(
            [100, float("inf")],
            [0.02, 0.08]
        )
      
