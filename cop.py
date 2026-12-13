
import math


def calculate_center_of_pressure(forces, positions):
    """
    Calculate the center of pressure from discrete vertical forces.

    Parameters:
        forces (list): Vertical force values in Newtons.
        positions (list): Corresponding positions in meters.

    Returns:
        float: Center of pressure position in meters.
    """

    if len(forces) != len(positions) or len(forces) == 0:
        raise ValueError("Forces and positions must have equal non-zero lengths.")

    if not all(math.isfinite(v) for v in forces + positions):
        raise ValueError("All inputs must be finite numbers.")

    total_force = sum(forces)

    if math.isclose(total_force, 0.0):
        raise ValueError("Total force must not be zero.")

    weighted_position = sum(
        force * position
        for force, position in zip(forces, positions)
    )

    return weighted_position / total_force


if __name__ == "__main__":
    forces = [100.0, 200.0, 300.0]
    positions = [0.02, 0.05, 0.08]

    cop = calculate_center_of_pressure(forces, positions)

    print(f"Center of Pressure: {cop:.4f} m")
  
