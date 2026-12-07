import random

liste = ['Crafting Genius', 'World Savior', 'Master Explorer',
         'Collector Supreme', 'Strategist', 'Untouchable',
         'Boss Slayer', 'Speed Runner', 'Survivor',
         'Sharp Mind', 'Treasure Hunter', 'First Steps',
         'Hidden Path Finder', 'Unstoppable']


def gen_player_achievement() -> set[str]:
    index_aleatoire = random.randint(1, 13)
    achievements: set[str] = set()
    while len(achievements) < index_aleatoire:
        finish = random.choice(liste)
        achievements.add(finish)
    return (achievements)


def main() -> None:
    alice = gen_player_achievement()
    charlie = gen_player_achievement()
    bob = gen_player_achievement()
    dylan = gen_player_achievement()
    All_destin = alice.union(charlie, bob, dylan)
    common = alice.intersection(charlie, bob, dylan)
    only_alice = alice.difference(charlie, bob, dylan)
    only_bob = bob.difference(alice, charlie, dylan)
    only_charlie = charlie.difference(alice, bob, dylan)
    only_dylan = dylan.difference(alice, charlie, bob)
    miss_alice = All_destin.difference(alice)
    miss_bob = All_destin.difference(bob)
    miss_charlie = All_destin.difference(charlie)
    miss_dylan = All_destin.difference(dylan)
    print("=== Achievement Tracker System ===\n")
    print("Player alice: ", alice)
    print("Player Charlie: ", charlie)
    print("Player Bob: ", bob)
    print("Player Dylan: ", dylan)
    print()
    print("All distinct achievements: ", All_destin)
    print()
    print("Common achievements: ", common)
    print()
    print("Only Alice has: ", only_alice)
    print("Only Bob has: ", only_bob)
    print("Only Charlie has: ", only_charlie)
    print("Only Dylan has: ", only_dylan)
    print()
    print("Alice is missing: ", miss_alice)
    print("Bob is missing: ", miss_bob)
    print("Charlie is missing: ", miss_charlie)
    print("Dylan is missing:", miss_dylan)


if __name__ == "__main__":
    main()
