#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int, growth: float):
        self.name = name
        self.height = height
        self.age = age
        self.growth = growth
        self.initial_height = height

    def grow(self):
        self.height += self.growth

    def plant_age(self):
        self.age += 1
        self.grow()

    def show(self):
        print(f"{self.name}: {round(self.height, 2)}cm, {self.age} days old")

    def total_growth(self):
        return round(self.height - self.initial_height, 2)
    
if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    rose = Plant("Rose", 25, 30, 0.8)

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.show()
        rose.plant_age()

    print(f"Growth this week {rose.total_growth()}cm")