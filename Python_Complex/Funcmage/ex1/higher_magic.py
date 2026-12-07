from collections.abc import Callable


def heal(target: str, power: int) -> str:
    return f"heal hits {target} for {power} HP"


def fireball(target: str, power: int) -> str:
    return f"fireball hits {target} for {power} HP"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)
    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def caster(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"
    return caster


def spell_sequence(spells: list[Callable]) -> Callable:
    def sequence(target: str, power: int) -> list[str]:
        return list(map(lambda x: x(target, power), spells))
    return sequence


def main():
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(f"Combined spell result: {combined('Dragon', 10)}")

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 5)
    print(f"Original: {fireball('Dragon', 10)}")
    print(f"Amplified: {mega_fireball('Dragon', 10)}")

    print("\nTesting conditional caster...")
    strong_only = conditional_caster(lambda t, x: x >= 20, fireball)
    print(f"Power 25: {strong_only('Goblin', 25)}")
    print(f"Power 5: {strong_only('Goblin', 5)}")

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal, mega_fireball])
    print(f"Sequence result: {sequence('Troll', 10)}")


if __name__ == "__main__":
    main()
