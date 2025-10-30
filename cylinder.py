"""Volume and area of cylinder, with exceptions and user-friendly messages.
TPRG2131 Fall 2025 Test 1
Name: Faizan Patel
Student ID: 100998579
"""

from math import pi


def volume_cylinder(diameter, height):
    """Calculate the volume of a cylinder given diameter and height."""
    if height < 0:
        raise ValueError("Height cannot be negative.")
    radius = diameter / 2.0
    volume = pi * (radius ** 2) * height
    return volume


def area_cylinder(diameter, height):
    """Calculate the surface area of a cylinder given diameter and height."""
    if height < 0:
        raise ValueError("Height cannot be negative.")
    radius = diameter / 2.0
    area = 2.0 * pi * radius * (height + radius)
    return area


if __name__ == "__main__":
    print("Welcome to the Cylinder Calculator!")
    print("You can press CTRL-C anytime to quit.\n")

    while True:
        try:
            dia = float(input("Enter the diameter: "))
            high = float(input("Enter the height: "))

            vol = volume_cylinder(dia, high)
            area = area_cylinder(dia, high)

            print(f"The volume is {vol:.4f}")
            print(f"The surface area is {area:.4f}\n")

        except ValueError as ve:
            print("Error:", ve)
            print("Please enter a positive value for height.\n")

        except KeyboardInterrupt:
            print("\nGoodbye! Thanks for using the cylinder calculator.")
            break
