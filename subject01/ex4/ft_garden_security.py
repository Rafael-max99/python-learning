#!/usr/bin/env python3

class Plant:
    def __init__(self, name: str, height: float, age: int):
        self.name = name.capitalize()

        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            self._height = 0
        else:
            self._height = height

        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = age

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age
        
    def set_height(self, new_height):
        if new_height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {new_height}cm")

    def set_age(self, new_age):
        if new_age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age
            print(f"Age updated: {new_age} days")

    def show(self):
        return f"{self.name}: {self._height}cm, {self._age} days old"
    
if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("rose", 15.0, 10)
    print(f"Plant created: {rose.show()}\n")

    rose.set_height(25.0)
    rose.set_age(30)

    rose.set_height(-5.0)
    rose.set_age(-10)

    print(f"\nCurrent state: {rose.show()}")
