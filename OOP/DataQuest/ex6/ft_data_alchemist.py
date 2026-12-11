import random as rn

PLAYERS: list[str] = [
    "nova",
    "Orion",
    "vega",
    "LYRA",
    "atlas",
    "sirius",
    "Althea",
]

if __name__ == "__main__":
    print("=== Game Data Alchemist ===")

    cap = [p.capitalize() for p in PLAYERS]
    were_cap = [p for p in PLAYERS if p == p.capitalize()]

    print(f"Initial list of players: {PLAYERS}")
    print(f"New list with all names capitalized: {cap}")
    print(f"New list of capitalized names only: {were_cap}")

    sc: dict[str, int] = {player: rn.randint(0, 1000) for player in cap}
    print(f"Score dict: {sc}")
    average = sum([sc[p] for p in sc]) / len(sc)
    print(f"Score average is {round(average, 2)}")
    higher: dict[str, int] = {p: sc[p] for p in sc if sc[p] > average}
    print(f"High scores: {higher}")
