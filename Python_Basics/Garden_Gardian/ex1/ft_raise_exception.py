
def input_temperature(temp_str: int) -> None:
    tmp = int(temp_str)
    if tmp >= 40:
        raise ValueError("100°C is too hot for plants (max 40°C)")
    if tmp <= 0:
        raise ValueError("-50°C is too clod for plants (min 0°C)")
    return


def test_temperature():
    print("=== Garden Temperature ===")
    print()
    print("Input data is '25'")
    try:
        tmp = input_temperature("25")
        print(f"Temperature is now {tmp}°C")
    except Exception as Error:
        print(f"Caught input_temperature error: {Error}")
    print()
    print("Input data is 'abc'")
    try:
        tmp = input_temperature("abc")
        print(f"Temperature is now {tmp}°C")
    except Exception as Error:
        print(f"Caught input_temperature error: {Error}")
    print()
    print("Input data is '100'")
    try:
        tmp = input_temperature("100")
        print(f"Temperature is now {tmp}°C")
    except Exception as Error:
        print(f"Caught input_temperature error: {Error}")
    print()
    print("Inpute data is '-50'")
    try:
        tmp = input_temperature("-50")
        print(f"Temperature is now {tmp}°C")
    except Exception as Error:
        print(f"Caught input_temperature error: {Error}")
    print()
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
