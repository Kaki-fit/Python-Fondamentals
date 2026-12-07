from ex0 import CreatureFactory
from ex1 import HealCapability, TransformCapability
from ex1 import HealingCreatureFactory, TransformCreatureFactory


def test_healing(factory: CreatureFactory) -> None:
    print("Testing Creature with healing capability")
    for label, creature in (("base", factory.create_base()),
                            ("evolved", factory.create_evolved())):
        print(f"{label}:")
        print(creature.script())
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())


def test_transform(factory: CreatureFactory) -> None:
    print("Testing Creature with transform capability")
    for label, creature in (("base", factory.create_base()),
                            ("evolved", factory.create_evolved())):
        print(f"{label}:")
        print(creature.script())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


def main() -> None:
    test_healing(HealingCreatureFactory())
    print()
    test_transform(TransformCreatureFactory())


if __name__ == "__main__":
    main()
