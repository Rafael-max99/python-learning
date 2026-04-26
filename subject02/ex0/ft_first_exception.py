#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    num: int = int(temp_str)
    return num

def test_temperature() -> None:
    data1: str = "25"
    data2: str = "abc"

    try:
        print(f"\nInput data is '{data1}'")
        temp: int = input_temperature(data1)
        print(f"Temperature is now {temp}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    try:
        print(f"\nInput data is '{data2}'")
        temp: int = input_temperature(data2)
        print(f"Temperature is now {temp}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
