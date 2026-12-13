
import math


def calculate_load(force, area):
    """
    Calculate mechanical load per unit area.

    Parameters:
        force (float): Applied force in Newtons.
        area (float): Contact area in square meters.

    Returns:
        float: Load intensity in Pascals.
    """

    if not all(math.isfinite(v) for v in (force, area)):
        raise ValueError("Inputs must be finite numbers.")

    if area <= 0:
        raise ValueError("Area must be greater than zero.")

    return force / area


if __name__ == "__main__":
    force = 700.0
    area = 0.014

    load = calculate_load(force, area)

    print(f"Applied Force: {force} N")
    print(f"Contact Area: {area} m^2")
    print(f"Load Intensity: {load:.2f} Pa")
    print(f"Load Intensity: {load / 1000:.2f} kPa")
  
