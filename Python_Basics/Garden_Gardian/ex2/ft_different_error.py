def garden_operation(test):
    if test == 0:
        return int("abc")
    if test == 1:
        return 10 / 0
    if test == 2:
        return open("/non/existent/file")
    if test == 3:
        return "test" + 25
    return ""


def test_operation():
    print("=== Garden Error Types Demo ===")

    for day in range(4):
        print(f"Testing opreation {day}...")
        try:
            result = garden_operation(day)
            print(f"Operation completed successfully {result}")
        except ValueError as Error:
            print(f"Caught ValueError: {Error}")
        except ZeroDivisionError as Error:
            print(f"Caught ZeroDivisionError: {Error}")
        except FileNotFoundError as Error:
            print(f"Caught FileNotFoundError: {Error}")
        except TypeError as Error:
            print(f"Caught TypeError: {Error}")
    print("Testing operation 4...\nOperation completed successfully")
    print()
    print("All error types tested successfully!")


if __name__ == "__main__":
    test_operation()
