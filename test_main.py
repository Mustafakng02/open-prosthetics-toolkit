
import pytest
from main import calculate_joint_moment


def test_basic_joint_moment():
    assert calculate_joint_moment(100, 0.05) == 5.0


def test_zero_force():
    assert calculate_joint_moment(0, 0.05) == 0.0


def test_zero_moment_arm():
    assert calculate_joint_moment(100, 0) == 0.0


def test_negative_force():
    assert calculate_joint_moment(-100, 0.05) == -5.0


def test_invalid_input():
    with pytest.raises(ValueError):
        calculate_joint_moment(float("nan"), 0.05)
      
