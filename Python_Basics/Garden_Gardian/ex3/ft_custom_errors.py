class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error"):
        self.message = message
        super().__init__(self.message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknow plant error"):
        self.message = message
        super().__init__(self.message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknow water error"):
        self.message = message
        super().__init__(self.message)


def ft_test_errors(temp: int, water_level: int, plant: str) -> None:
    if temp > 15 and water_level <= 0:
        raise PlantError(f"The {plant} plant is wilting!")
    elif water_level <= 0:
        raise WaterError("Not enough water in the tank!")


def main() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    try:
        print("Testing PlantError...")
        ft_test_errors(16, 0, "tomato")
    except PlantError as Error:
        print(f"Caught PlantError: {Error}\n")
    try:
        print("Testing WaterError...")
        ft_test_errors(14, 0, "tomato")
    except WaterError as Error:
        print(f"Caught WaterError: {Error}\n")
    print("Testing catching all garden errors...")
    try:
        ft_test_errors(16, 0, "tomato")
    except GardenError as Error:
        print(f"Caught GardenError: {Error}")
    try:
        ft_test_errors(14, 0, "tomato")
    except GardenError as Error:
        print(f"Caught GardenError: {Error}\n")
    print("All custom error types work correctly!")


if __name__ == "__main__":
    main()