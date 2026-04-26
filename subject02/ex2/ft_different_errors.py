#!/usr/bin/env python3

def garden_operations(operation_number: int) -> int:
    if operation_number == 0:
        int("abc") # ValueError
    elif operation_number == 1:
        10 / 0 # ZeroDivisionError
    elif operation_number == 2:
        open("/non/existent/file") # FileNotFoundError
    elif operation_number == 3:
        "text" + 5 # TypeError
    else:
        return "OK"
    
def test_error_types() -> None:
    for num in range(5):
        print(f"Testing operation {num}...")
        try:
            result: int = garden_operations(num)
            if result == "OK":
                print("Operation completed successfully.")

        except ValueError as e:
            print(f"Caught ValueError: {e}")
        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")
        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")
        except TypeError as e:
            print(f"Caught TypeError: {e}")

    print("\nAll error types tested successfully!")

if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()