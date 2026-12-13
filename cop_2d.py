import math


def calculate_center_of_pressure_2d(forces, positions):
    """
    Calculate 2D center of pressure.

    forces: Non-negative vertical forces in Newtons.
    positions: (x, y) coordinates in meters.

    Returns:
        (cop_x, cop_y) in meters.
    """

    if not isinstance(forces, (list, tuple)):
        raise ValueError("Forces must be a list or tuple.")

    if not isinstance(positions, (list, tuple)):
        raise ValueError("Positions must be a list or tuple.")

    if not forces or len(forces) != len(positions):
        raise ValueError("Input lists must have equal non-zero lengths.")

    for force, position in zip(forces, positions):

        if isinstance(force, bool) or not isinstance(force, (int, float)):
            raise ValueError("Forces must be numeric.")

        if not math.isfinite(force) or force < 0:
            raise ValueError("Forces must be finite and non-negative.")

        if not isinstance(position, (list, tuple)) or len(position) != 2:
            raise ValueError("Each position must contain X and Y.")

        if not all(
            isinstance(v, (int, float))
            and not isinstance(v, bool)
            and math.isfinite(v)
            for v in position
        ):
            raise ValueError("Coordinates must be finite numbers.")

    total_force = sum(forces)

    if total_force <= 0:
        raise ValueError("Total force must be greater than zero.")

    cop_x = sum(
        f * p[0] for f, p in zip(forces, positions)
    ) / total_force

    cop_y = sum(
        f * p[1] for f, p in zip(forces, positions)
    ) / total_force

    return cop_x, cop_y
