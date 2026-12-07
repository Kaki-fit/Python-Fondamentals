class Plant:
    def __init__(self, flower: str, size: float, days: int):
        self.flower = flower
        self.size = size
        self.days = days

    def grow(self):
        self.size = round(self.size + 0.8, 1)

    def age(self):
        self.days += 1

    def show(self):
        print(f"Created: {self.flower}: {self.size}cm,"
              f" {self.days} days old")


def main() -> None:
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 120)

    rose.show()
    oak.show()
    cactus.show()
    sunflower.show()
    fern.show()


if __name__ == "__main__":
    main()
