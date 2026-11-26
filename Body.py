class Body:
    def __init__(self, mass, specific_heat, temperature):
        self.mass = mass
        self.specific_heat = specific_heat
        self.temperature = temperature

    def add_heat(self, heat):
        delta_temperature = heat / (self.mass * self.specific_heat)
        self.temperature = self.temperature + delta_temperature
        return self.temperature


# Test the physical body independently of the GUI.
if __name__ == "__main__":
    body = Body(2, 500, 20)
    print("Initial temperature:", body.temperature, "C")
    print("After adding 1000 J:", body.add_heat(1000), "C")
    print("After removing 2000 J:", body.add_heat(-2000), "C")
