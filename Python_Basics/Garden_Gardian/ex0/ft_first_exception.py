def input_temperature(temp_str: str) -> int:
    tmp = int(temp_str)
    return tmp


def main():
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
    print("All tests completed - program didn't crash!")


if __name__ == "__main__":
    main()
