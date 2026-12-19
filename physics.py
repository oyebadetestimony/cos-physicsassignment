"""A small collection of common physics formulas."""


def speed(distance, time):
    """Calculate speed (m/s)."""
    if time == 0:
        raise ValueError("Time cannot be zero.")
    return distance / time


def force(mass, acceleration):
    """Calculate force (N)."""
    return mass * acceleration


def kinetic_energy(mass, velocity):
    """Calculate kinetic energy (J)."""
    return 0.5 * mass * velocity**2


def density(mass, volume):
    """Calculate density (kg/m^3)."""
    if volume == 0:
        raise ValueError("Volume cannot be zero.")
    return mass / volume


def work(force_value, distance):
    """Calculate work (J)."""
    return force_value * distance


if __name__ == "__main__":
    print("Physics formula examples")
    print(f"Speed: {speed(100, 20)} m/s")
    print(f"Force: {force(10, 3)} N")
    print(f"Kinetic energy: {kinetic_energy(2, 5)} J")
    print(f"Density: {density(50, 10)} kg/m^3")
    print(f"Work: {work(20, 5)} J")
