def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda x: x["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda x: x["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda x: f"* {x} *", spells))


def mage_stats(mages: list[dict]) -> dict:
    if not mages:
        return {"max_power": 0, "min_power": 0, "avg_power": 0.0}
    most = max(mages, key=lambda x: x["power"])
    least = min(mages, key=lambda x: x["power"])
    total = sum(map(lambda x: x["power"], mages))
    return {
        "max_power": most["power"],
        "min_power": least["power"],
        "avg_power": round(total / len(mages), 2),
    }


if __name__ == "__main__":
    artifacts = [
        {"name": "Fire Staff", "power": 92, "type": "weappon"},
        {"name": "Crystal Orb", "power": 85, "type": "magic"},
        {"name": "Dark spled", "power": 50, "type": "magic"}
        ]

    listspells = ["bibidi", "babidi", "bou"]

    mages = [
        {"name": "harry", "power": 50},
        {"name": "soron", "power": 70},
        {"name": "gandalf", "power": 90},
        ]
    print("\nTesting artifact sorter...")
    print(f"dict sorted: {artifact_sorter(artifacts)}")
    print("\nTesting power filter...")
    print(f"dict filtered: {power_filter(mages, 90)}")
    print("\nTesting spell transformer...")
    print(f"dict filtered: {spell_transformer(listspells)}")
    print("\nTesting mage stats...")
    print(f"mage stats: {mage_stats(mages)}")
