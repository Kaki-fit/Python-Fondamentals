from ex0 import FlameFactory
from ex0 import AquaFactory
from ex0 import CreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.script())
    print(base.attack())
    print(evolved.script())
    print(evolved.attack())
    print()


def battle(f1: CreatureFactory, f2: CreatureFactory) -> None:
    print("Testing battle")
    c1 = f1.create_base()
    c2 = f2.create_base()
    print(c1.script())
    print(" vs.")
    print(c2.script())
    print(" fight!")
    print(c1.attack())
    print(c2.attack())


def main() -> None:
    fire = FlameFactory()
    water = AquaFactory()
    test_factory(fire)
    test_factory(water)
    battle(fire, water)


if __name__ == "__main__":
    main()
