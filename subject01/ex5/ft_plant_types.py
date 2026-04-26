#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name.capitalize()
        self._height = height
        self._age = age

    def show(self):
        return f"{self.name}: {self._height}cm, {self._age} days old"
    
class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str):
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self):
        self._bloomed = True

    def show(self):
        base = super().show()
        result = f"{base}\nColor: {self.color}"

        if self._bloomed:
            result += f"\n{self.name} is blooming beautifully!"
        else:
            result += f"\n{self.name} has not bloomed yet"
        return result
    
class Tree(Plant):
    def __init__(self, name: str, height: float, age: int, trunk_diameter: float):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._has_shade = False

    def produce_shade(self):
        self._has_shade = True

    def show(self):
        base = super().show()
        result = f"{base}\nTrunk diameter: {self.trunk_diameter}cm"
        if self._has_shade:
            result += f"\nTree {self.name} now produces a shade of {self._height}cm long and {self.trunk_diameter}cm wide."
        return result

class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str, nutritional_value: int):
        super().__init__(name, height, age)
        self._harvest_season = harvest_season.capitalize()
        self._nutritional_value = nutritional_value

    def age(self, days):
        self._age += days
        self._nutritional_value += days

    def grow(self, growth):
        self._height += growth
        self._nutritional_value = round(self._nutritional_value + growth)

    def show(self):
        base = super().show()
        result = f"{base}\nHarvest Season: {self._harvest_season}\nNutritional Value: {self._nutritional_value}"
        return result
    
if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    rose = Flower("rose", 15.0, 10, "red")
    print(f"=== Flower\n{rose.show()}")
    rose.bloom()
    print(f"[asking the rose to bloom]\n{rose.show()}")

    oak = Tree("oak", 200.0, 365, 5.0)
    print(f"\n=== Tree\n{oak.show()}")
    oak.produce_shade()
    print(f"[asking the oak to produce shade]\n{oak.show()}")

    tomato = Vegetable("tomato", 5.0, 10, "april", 0)
    print(f"\n=== Vegetable\n{tomato.show()}")
    tomato.age(20)
    tomato.grow(42.0)
    print(f"[make tomato grow and age for 20 days]\n{tomato.show()}")
