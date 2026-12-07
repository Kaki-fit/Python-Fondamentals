from collections.abc import Callable
from typing import Any


def mage_counter() -> Callable:
    count = 0

    def counter() -> int:
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> Callable:
    stock = initial_power

    def count(power: int) -> int:
        nonlocal stock
        stock += power
        return stock
    return count


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    def enchantment(type: str) -> str:
        return f"{enchantment_type} {type}"
    return enchantment


def memory_vault() -> dict[str, Callable]:
    memory: dict[str, Any] = {}

    def stock(key: str, value: Any) -> None:
        memory[key] = value
        return None

    def next(key: str) -> Any:
        return memory.get(key, "Memory not found")
    return {"store": stock, "recall": next}


def main():
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")

    print("\nTesting spell accumulator...")
    acc = spell_accumulator(100)
    print(f"Base 100, add 20: {acc(20)}")
    print(f"Base 100, add 30: {acc(30)}")

    print("\nTesting enchantment factory...")
    print(enchantment_factory("Flaming")("Sword"))
    print(enchantment_factory("Frozen")("Shield"))

    print("\nTesting memory vault...")
    vault = memory_vault()
    vault["store"]("secret", 42)
    print("Store 'secret' = 42")
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
