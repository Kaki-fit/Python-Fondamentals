import random


def main() -> None:
    print("=== Game Data Alchemist ===\n")
    players: list[str] = ["Alice", "bob", "Charlie",
                          "dylan", "Emma", "Gregory",
                          "john", "kevin", "Liam"]
    print(f"Initial list of player: {players}")

    all_capitalized: list[str] = [name.capitalize() for name in players]
    print(f"New list with of all names capitalize: {all_capitalized}")

    already_capitalized: list[str] = [name for name in players if
                                      name == name.capitalize]
    print(f"New list of capitalized name only: {already_capitalized}\n")

    scores: dict[str, int] = {name: random.randint(1, 999)
                              for name in all_capitalized}
    print(f"Score dict: {scores}")

    average: float = round(sum(scores.values()) / len(scores), 2)
    print(f"Score averasge is {average}")

    high_scores: dict[str, int] = {name: score for name,
                                   score in scores.items() if score > average}
    print(f"High scores: {high_scores}")


if __name__ == "__main__":
    main()
