import pytest
from cop_2d import calculate_center_of_pressure_2d


def test_basic_2d_cop():
    forces = [100, 200, 300]
    positions = [
        (0.02, 0.01),
        (0.05, 0.04),
        (0.08, 0.07)
    ]

    cop_x, cop_y = calculate_center_of_pressure_2d(
        forces, positions
    )

    assert cop_x == pytest.approx(0.06)
    assert cop_y == pytest.approx(0.05)


def test_equal_forces():
    forces = [100, 100]
    positions = [(0.02, 0.02), (0.08, 0.08)]

    cop_x, cop_y = calculate_center_of_pressure_2d(
        forces, positions
    )

    assert cop_x == pytest.approx(0.05)
    assert cop_y == pytest.approx(0.05)


def test_invalid_lengths():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            [100, 200], [(0.02, 0.01)]
        )


def test_zero_total_force():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            [0, 0], [(0.02, 0.01), (0.08, 0.07)]
        )


def test_invalid_coordinate():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            [100], [(float("inf"), 0.02)]
        )


def test_invalid_position_dimensions():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            [100], [(0.02,)]
        )


def test_negative_force():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            [-100, 200],
            [(0.02, 0.01), (0.08, 0.07)]
        )


def test_non_numeric_force():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            ["invalid"], [(0.02, 0.01)]
        )


def test_non_numeric_coordinate():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            [100], [("invalid", 0.02)]
        )


def test_invalid_positions_type():
    with pytest.raises(ValueError):
        calculate_center_of_pressure_2d(
            [100], [5]
        )
