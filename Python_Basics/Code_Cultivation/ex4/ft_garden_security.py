class Plant:
    def __init__(self, flower: str, size: float, days: int) -> None:
        self.flower = flower
        if size < 0:
            print(f"{flower}: Error, height can't be negative")
            self.size = 0.0
        else:
            self.size = size
        if days < 0:
            print(f"{flower}: Error, age can't be negative")
            self.days = 0
        else:
            self.days = days

    def first(self) -> None:
        print(f"Plant created: {self.flower}: {self.size}cm,"
              f" {self.days} days old")

    def last(self) -> None:
        print(f"Current state: {self.flower}: {self.size}cm,"
              f" {self.days} days old")

    def set_height(self, size: float) -> None:
        if size < 0:
            print(f"{self.flower}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.size = size
            print(f"Height updated: {round(size)}cm")

    def set_age(self, days: int) -> None:
        if days < 0:
            print(f"{self.flower}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self.days = days
            print(f"Age updated: {days} days")

    def get_height(self) -> float:
        return self.size

    def get_age(self) -> int:
        return self.days


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    rose.first()
    rose.set_height(25.0)
    rose.set_age(30)
    print()
    rose.set_height(-5.0)
    rose.set_age(-3)
    print()
    rose.last()


if __name__ == "__main__":
    main()
