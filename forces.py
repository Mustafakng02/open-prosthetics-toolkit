
import math


def calculate_resultant_force(fx, fy):
    """
    Calculate the resultant force from two perpendicular components.

    Parameters:
        fx (float): Horizontal force component in Newtons.
        fy (float): Vertical force component in Newtons.

    Returns:
        tuple: Resultant magnitude (N) and direction (degrees).
    """

    if not all(math.isfinite(v) for v in (fx, fy)):
        raise ValueError("Force components must be finite numbers.")

    magnitude = math.hypot(fx, fy)
    angle = math.degrees(math.atan2(fy, fx))

    return magnitude, angle


if __name__ == "__main__":
    fx = 30.0
    fy = 40.0

    magnitude, angle = calculate_resultant_force(fx, fy)

    print(f"Horizontal Force: {fx} N")
    print(f"Vertical Force: {fy} N")
    print(f"Resultant Force: {magnitude:.2f} N")
    print(f"Direction: {angle:.2f} degrees")
  
