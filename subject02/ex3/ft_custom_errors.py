#!/usr/bin/env python3

class GardenError(Exception):
    def __init__(self, message = "Unknown garden error"):
        super().__init__(message)

class PlantError(GardenError):
    def __init__(self, message = "Unknown plant error"):
        super().__init__(message)

class WaterError(GardenError):
    def __init__(self, message = "Unknown water error"):
        super().__init__(message)

def check_plant():
    raise PlantError("The tomato plant is wilting!")

def check_water():
    raise WaterError("Not enough water in the tank!")

def test_error_types():
    print("\nTesting PlantError...")
    try:
        check_plant()
    except PlantError as e:
        print(f"Caught a PlantError: {e}")

    print("\nTesting WaterError...")
    try:
        check_water()
    except WaterError as e:
        print(f"Caught a WaterError: {e}")

    print("\nTesting catching all garden errors...")
    try:
        check_plant()
    except GardenError as e:
        print(f"Caught a GardenError: {e}")

    try:
        check_water()
    except GardenError as e:
        print(f"Caught a GardenError: {e}")

    print("\nAll custom error types work correctly!")

if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    test_error_types()
