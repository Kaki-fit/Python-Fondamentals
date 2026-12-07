class Plant():
    def __init__(self, name: str, size: float, days: int) -> None:
        self.name = name
        self.size = size
        self.days = days

    def show(self) -> None:
        print(f"{self.name}:  {self.size}cm, {self.days} days old")


class Static:
    @staticmethod
    def is_older_than_a_year(days: int) -> bool:
        return days > 365


class Stat():
    def __init__(self, color: str, grow: int, age: int, sho: int) -> None:
        self.color = color
        self.grow = grow
        self.age = age
        self.sho = sho

    def show(self) -> None:
        print(f"[statistics for {self.color}]")
        print(f"Stats: {self.grow} grow, {self.age} age, {self.sho} show")


class Flower(Plant):
    def __init__(self, flower, size, days, color: str) -> None:
        super().__init__(flower, size, days)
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
        self.size += 8


class Tree(Plant):
    def __init__(self, name, size, days, trunk_diameter: float) -> None:
        super().__init__(name, size, days)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter:  {self.trunk_diameter}cm")

    def produce_shade(self) -> None:
        print("[asking the oak to produce shade]")
        print(f"Tree {self.name} now produces a shade "
              f"of {self.size}cm long and {self.trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, name, size, days, season: str, value: int) -> None:
        super().__init__(name, size, days)
        self.season = season
        self.value = value
        self.bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self.season}")
        if not self.bloomed:
            print(f"{self.name} has not bloomed yet")
        else:
            print(f"{self.name} is blooming beautifully!")
        print(f"Seeds: {self.value}")


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Static.is_older_than_a_year(30)}")
    print(f"Is 400 days more than a year?"
          f" -> {Static.is_older_than_a_year(400)}\n")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    yu = Stat("Rose", 0, 0, 1)
    yu.show()
    print("[asking the rose to grow and bloom]")
    rose.bloom()
    rose.show()
    yu = Stat("Rose", 1, 0, 2)
    yu.show()

    print()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    yu = Stat("Oak", 0, 0, 1)
    yu.show()
    print("0 shade")
    oak.produce_shade()
    yu = Stat("Oak", 0, 0, 1)
    yu.show()
    print("1 shade")
    print()

    print("=== Seed")
    sunn = Vegetable("Sunflower", 80.0, 45, "yellow", 0)
    sunn.show()
    print("[make sunflower grow, age and bloom]")
    sunn = Vegetable("Sunflower", 110.0, 65, "yellow", 42)
    sunn.bloomed = True
    sunn.show()
    yu = Stat("Sunflower", 1, 1, 2)
    yu.show()

    print()
    print("===Anonymous")
    known = Plant("Unknown plant", 0.0, 0)
    known.show()
    yu = Stat("Unknown plant", 0, 0, 1)
    yu.show()


if __name__ == "__main__":
    main()
