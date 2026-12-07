class Plant():
    def __init__(self, name: str, size: float, days: int) -> None:
        self.name = name
        self.size = size
        self.days = days

    def show(self) -> None:
        print(f"{self.name}:  {self.size}cm, {self.days} days old")


class Flower(Plant):
    def __init__(self, name, size, days, color: str) -> None:
        super().__init__(name, size, days)
        self.color = color
        self.bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color:  {self.color}")
        if not self.bloomed:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")

    def bloom(self) -> None:
        self.bloomed = True


class Tree(Plant):
    def __init__(self, name, size, days, trunk_diameter: float) -> None:
        super().__init__(name, size, days)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter:  {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(f"Tree {self.name} now produces a shade"
              f" of {self.size}cm long and {self.trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, fruit, size, days, season: str, value: int) -> None:
        super().__init__(fruit, size, days)
        self.season = season
        self.value = value

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.season}")
        print(f"Nutritional value: {self.value}")


def main() -> None:
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    oak.produce_shade()
    print()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April ", 0)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato = Vegetable("Tomato", 47.0, 30, "April", 20)
    tomato.show()


if __name__ == "__main__":
    main()
