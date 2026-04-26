#!/usr/bin/env python3

def input_temperature(temp_str: str) -> int:
    temp: int = int(temp_str)
    
    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    
    return temp

def test_temperature() -> None:
    data1: str = "25"
    data2: str = "abc"
    data3: str = "100"
    data4: str = "-50"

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

    try:
        print(f"\nInput data is '{data3}'")
        temp: int = input_temperature(data3)
        print(f"Temperature is now {temp}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    try:
        print(f"\nInput data is '{data4}'")
        temp: int = input_temperature(data4)
        print(f"Temperature is now {temp}°C")
    except Exception as e:
        print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")

if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()