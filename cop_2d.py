
import math


def calculate_center_of_pressure_2d(forces, positions):
    """
    Calculate 2D center of pressure.

    forces: Vertical forces in Newtons.
    positions: (x, y) coordinates in meters.

    Returns:
        (cop_x, cop_y) in meters.
    """

    if not forces or len(forces) != len(positions):
        raise ValueError("Input lists must have equal non-zero lengths.")

    for force, position in zip(forces, positions):
        if not math.isfinite(force):
            raise ValueError("Forces must be finite.")

        if len(position) != 2:
            raise ValueError("Each position must contain X and Y.")

        if not all(math.isfinite(v) for v in position):
            raise ValueError("Coordinates must be finite.")

    total_force = sum(forces)

    if math.isclose(total_force, 0.0):
        raise ValueError("Total force must not be zero.")

    cop_x = sum(
        f * p[0] for f, p in zip(forces, positions)
    ) / total_force

    cop_y = sum(
        f * p[1] for f, p in zip(forces, positions)
    ) / total_force

    return cop_x, cop_y
  
