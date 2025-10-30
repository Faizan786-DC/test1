""" resistors.py -- Resistors problem for Test 1 
TPRG2131 Fall 2025 Test 1
Name: Faizan Patel
Student ID: 100998579
"""

# This program models resistors and variable resistors using Ohm's law.
# A Resistor has a fixed resistance.
# A VariableResistor can change its resistance as a percentage of the fixed value.


class Resistor:
    """Model a fixed resistor."""
    def __init__(self, res):
        """Constructor sets the fixed resistance in ohms."""
        self.resistance = res   # resistance in ohms

    def current(self, voltage):
        """Given a voltage across the resistor, return the current."""
        return voltage / self.resistance

    def __str__(self):
        """Return a string that describes the resistor."""
        return "R=" + str(self.resistance)

# A. Create the VariableResistor class that inherits Resistor


class VariableResistor(Resistor):
    """A resistor whose resistance can change as a percentage of the base value."""

    def __init__(self, res):
        """Constructor - start with the same base resistance as the parent."""
        super().__init__(res)            # call parent class constructor
        self.actual_resistance = res     # start at 100% by default


# B. Method to set the resistance percentage

    def set_resistance(self, percent):
        """Set the resistance as a percentage (0 to 100) of the base resistance."""
        if percent < 0 or percent > 100:
            print("Please enter a percentage between 0 and 100.")
        else:
            # convert percentage to actual resistance
            self.actual_resistance = (percent / 100.0) * self.resistance

 # C. Override the current() method
 
    def current(self, voltage):
        """Return the current using the actual (variable) resistance."""
        if self.actual_resistance == 0:
            print("Error: resistance is 0 ohms! Current would be infinite.")
            return None
        return voltage / self.actual_resistance

    def __str__(self):
        """Return a simple string showing both resistances."""
        return f"Variable R={self.actual_resistance:.2f} (base {self.resistance})"


if __name__ == "__main__":
    # create a normal resistor
    r1 = Resistor(1000.0)
    print("R1:", r1)
    print("R1: voltage=12.0, current=", r1.current(12.0))

    # create a variable resistor and test it
    r2 = VariableResistor(1000.0)
    print("R2:", r2)
    print("R2 100%: voltage=12.0, current=", r2.current(12.0))

    # now change resistance to 50%
    r2.set_resistance(50.0)
    print("R2 50%: voltage=12.0, current=", r2.current(12.0))
