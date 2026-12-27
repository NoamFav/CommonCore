def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda a: a["power"], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: "* " + s + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        "max_power": max(mages, key=lambda m: m["power"])["power"],
        "min_power": min(mages, key=lambda m: m["power"])["power"],
        "avg_power": round(sum(m["power"] for m in mages) / len(mages), 2),
    }


def main() -> None:
    artifacts = [
        {"name": "Fire Staff", "power": 72, "type": "weapon"},
        {"name": "Crystal Orb", "power": 91, "type": "focus"},
        {"name": "Rusty Ring", "power": 14, "type": "accessory"},
    ]
    mages = [
        {"name": "Alex", "power": 80, "element": "fire"},
        {"name": "Riley", "power": 95, "element": "ice"},
        {"name": "Jordan", "power": 63, "element": "wind"},
    ]
    spells = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")
    for artifact in artifact_sorter(artifacts):
        print(f"{artifact['name']}: {artifact['power']} power")

    print("\nTesting power filter (min 80)...")
    for mage in power_filter(mages, 80):
        print(f"{mage['name']}: {mage['power']} power")

    print("\nTesting spell transformer...")
    print(" ".join(spell_transformer(spells)))

    print("\nTesting mage stats...")
    print(mage_stats(mages))


if __name__ == "__main__":
    main()
