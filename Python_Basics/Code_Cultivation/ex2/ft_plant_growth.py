class Plant:
    def __init__(self, flower: str, size: float, days: int) -> None:
        self.flower = flower
        self.size = size
        self.days = days

    def grow(self):
        self.size = round(self.size + 0.8, 1)

    def age(self):
        self.days += 1

    def show(self):
        print(f"{self.flower}: {self.size}cm, {self.days} days old")


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)

    rose.show()
    start = rose.size
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        rose.grow()
        rose.age()
        rose.show()

    growth = round(rose.size - start, 1)
    print(f"Growth this week: {growth}cm")


if __name__ == "__main__":
    main()
