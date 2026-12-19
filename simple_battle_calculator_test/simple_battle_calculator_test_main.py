from simple_battle_calculator_test_unit_stats import UNIT_STATS

class Army:
    """Class for an army"""

    def __init__(self, units):
        self.units = units


    def calculate_size(self):
        """Calculate size of army from units"""

        size = 0

        for unit in self.units:
            size += unit.quantity

        return size


    def calculate_experience(self):
        """Calculate experience of army from units"""

        experience = 0

        for unit in self.units:
            temp = unit.quantity * unit.experience
            experience += temp

        size = self.calculate_size()

        if size == 0:
            return 0

        experience /= size

        return experience


    def calculate_strength(self):
        """Calculate the general strength of the army"""

        experience_importance = 1.0

        return self.calculate_size() * (
            1 + experience_importance * (self.calculate_experience() / 100)
        )


    def calculate_attack(self):
        """Calculate the total effective attack of the army"""

        attack = 0

        for unit in self.units:
            attack += unit.calculate_attack()

        return attack


    def calculate_defence(self):
        """Calculate the total effective defence of the army"""

        defence = 0

        for unit in self.units:
            defence += unit.calculate_defence()

        return defence




class UnitGroup:
    """Class to control unit types"""

    def __init__(self, unit_type, quantity, experience):
        self.unit_type = str(unit_type)
        self.quantity = int(quantity)
        self.experience = int(experience)
        self.attack = UNIT_STATS[self.unit_type]["attack"]
        self.defence = UNIT_STATS[self.unit_type]["defence"]


    def calculate_attack(self):
        """Calculate the effective attack of a unit"""

        experience_importance = 1.0

        return self.quantity * self.attack * (
            1 + experience_importance * (self.experience / 100)
        )


    def calculate_defence(self):
        """Calculate the effective defence of a unit"""

        experience_importance = 1.0

        return self.quantity * self.defence * (
            1 + experience_importance * (self.experience / 100)
        )




def simulate_battle(army1: Army, army2: Army):
    """Simulate a battle between two armies on a neutral plain"""

    defence_importance = 0.5

    army1_attack = army1.calculate_attack()
    army1_defence = army1.calculate_defence()

    army2_attack = army2.calculate_attack()
    army2_defence = army2.calculate_defence()

    army1_pressure = max(
        0, army1_attack - (army2_defence * defence_importance)
    )

    army2_pressure = max(
        0, army2_attack - (army1_defence * defence_importance)
    )

    print("\n--- BATTLE RESULTS ---")

    print("Army 1 offensive pressure:", army1_pressure)
    print("Army 2 offensive pressure:", army2_pressure)

    if army1_pressure > army2_pressure:
        print("Army 1 wins")

    elif army2_pressure > army1_pressure:
        print("Army 2 wins")

    else:
        print("Stalemate")




army1 = Army([
    UnitGroup("infantry", 1200, 80),
    UnitGroup("cavalry", 300, 90),
    UnitGroup("archers", 500, 75)
])

army2 = Army([
    UnitGroup("infantry", 1500, 60),
    UnitGroup("cavalry", 200, 70),
    UnitGroup("archers", 500, 65)
])


print("--- ARMY 1 ---")

print("Size:", army1.calculate_size())
print("Experience:", army1.calculate_experience())
print("Strength:", army1.calculate_strength())
print("Attack:", army1.calculate_attack())
print("Defence:", army1.calculate_defence())


print("\n--- ARMY 2 ---")

print("Size:", army2.calculate_size())
print("Experience:", army2.calculate_experience())
print("Strength:", army2.calculate_strength())
print("Attack:", army2.calculate_attack())
print("Defence:", army2.calculate_defence())


simulate_battle(army1, army2)