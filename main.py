
import math


def calculate_joint_moment(force, moment_arm):
    """
    Calculate joint moment.

    Parameters:
        force (float): Applied force in Newtons.
        moment_arm (float): Perpendicular distance in meters.

    Returns:
        float: Joint moment in Newton-meters.
    """

    if not math.isfinite(force) or not math.isfinite(moment_arm):
        raise ValueError("Inputs must be finite numbers.")

    return force * moment_arm


if __name__ == "__main__":
    force = 100.0
    moment_arm = 0.05

    moment = calculate_joint_moment(force, moment_arm)

    print(f"Applied Force: {force} N")
    print(f"Moment Arm: {moment_arm} m")
    print(f"Joint Moment: {moment:.2f} N.m")
  
