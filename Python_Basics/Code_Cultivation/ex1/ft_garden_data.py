class Plant:
    def __init__(self, flower: str, size: int, days: int) -> None:
        self.flower = flower
        self.size = size
        self.days = days

    def show(self):
        print(f"{self.flower}: {self.size}cm, {self.days} days old")


def main() -> None:
    print("=== Garden Plant Registry ===")
    rose = Plant("Rose", 25, 30)
    sunflower = Plant("Sunflower", 80, 45)
    cactus = Plant("Cactus", 15, 120)

    rose.show()
    sunflower.show()
    cactus.show()


if __name__ == "__main__":
    main()
