import random

ACHIEVEMENTS: list[str] = [
    "First Contact",
    "Escape Velocity",
    "Lightspeed",
    "Black Hole Survivor",
    "Asteroid Miner",
    "Star Mapper",
    "Void Walker",
    "Supernova",
    "Dark Matter Hunter",
    "Orbit Master",
    "Wormhole Navigator",
    "Moonwalker",
    "Comet Chaser",
    "Nebula Explorer",
    "Gravity Defier",
    "Solar Flare",
    "Deep Space Drifter",
    "Planet Hopper",
    "Event Horizon",
    "Starborn",
    "Cosmic Ray",
    "Rogue Planet",
    "Pulsar Pilot",
    "Galaxy Brain",
    "Zero G Hero",
    "Red Giant",
    "Quasar Seeker",
    "Ion Drive",
    "Last Light",
    "Big Bang",
]


def gen_player_achievements() -> set[str]:
    return set(random.sample(ACHIEVEMENTS, random.randint(13, 17)))


if __name__ == "__main__":
    print("=== Achievement Tracker System ===")

    # Create the players and assign set of achievements at random
    players: list[tuple[str, set[str]]] = [
        ("Nova", gen_player_achievements()),
        ("Orion", gen_player_achievements()),
        ("Vega", gen_player_achievements()),
        ("Lyra", gen_player_achievements()),
        ("Atlas", gen_player_achievements()),
        ("Sirius", gen_player_achievements()),
    ]

    # List of achievement of each player
    for name, achievements in players:
        print(f"Player {name}: {achievements}")

    # All distinct achievement owned (different than all the available ones)
    all_distinct: set[str] = set()
    for _, achievements in players:
        all_distinct = all_distinct.union(achievements)
    print(f"All distinct achievements: {all_distinct}")

    # All the achievement common to each player
    common = players[0][1]
    for _, achievements in players:
        common = common.intersection(achievements)
    print(f"Common achievements: {common}")

    # Exclusive to each player
    for name, achievements in players:
        others: set[str] = set()
        for other_name, other_ach in players:
            if other_name != name:
                others = others.union(other_ach)
        print(f"Only {name} has: {achievements.difference(others)}")

    # Missing for each player
    for name, achievements in players:
        print(
            f"{name} is missing: {set(ACHIEVEMENTS).difference(achievements)}"
        )
