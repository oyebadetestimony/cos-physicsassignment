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
    def get_number(prompt):
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Please enter a valid number.")


    def calculate_speed():
        distance = get_number("Enter distance (m): ")
        time = get_number("Enter time (s): ")
        try:
            print(f"Speed = {speed(distance, time)} m/s")
        except ValueError as error:
            print(error)


    def calculate_force():
        mass = get_number("Enter mass (kg): ")
        acceleration = get_number("Enter acceleration (m/s^2): ")
        print(f"Force = {force(mass, acceleration)} N")


    def calculate_kinetic_energy():
        mass = get_number("Enter mass (kg): ")
        velocity = get_number("Enter velocity (m/s): ")
        print(f"Kinetic energy = {kinetic_energy(mass, velocity)} J")


    def calculate_density():
        mass = get_number("Enter mass (kg): ")
        volume = get_number("Enter volume (m^3): ")
        try:
            print(f"Density = {density(mass, volume)} kg/m^3")
        except ValueError as error:
            print(error)


    def calculate_work():
        force_value = get_number("Enter force (N): ")
        distance = get_number("Enter distance (m): ")
        print(f"Work = {work(force_value, distance)} J")


    operations = {
        "1": ("Speed", calculate_speed),
        "2": ("Force", calculate_force),
        "3": ("Kinetic Energy", calculate_kinetic_energy),
        "4": ("Density", calculate_density),
        "5": ("Work", calculate_work),
    }

    while True:
        print("\nPhysics Formulas")
        for number, (name, _) in operations.items():
            print(f"{number}. {name}")
        print("6. Exit")

        choice = input("Choose an operation (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break

        operation = operations.get(choice)
        if operation is None:
            print("Invalid choice. Please select 1-6.")
            continue

        operation[1]()

        while True:
            continue_program = input("Would you like to continue? (yes/no): ").strip().lower()
            if continue_program in ("yes", "y"):
                break
            if continue_program in ("no", "n"):
                print("Goodbye!")
                raise SystemExit
            print("Please enter yes or no.")
