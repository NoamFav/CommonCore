from ex0 import CreatureFactory, SeaFactory, StrengthFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    AggressiveStrategy,
    BattleStrategy,
    DefensiveStrategy,
    InvalidStrategyError,
    NormalStrategy,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def battle(opponents: list[Opponent]) -> None:
    print(
        "*** Tournament ***",
        f"{len(opponents)} opponents involved",
        sep="\n",
    )
    fighters = [(factory.create_base(), strat) for factory, strat in opponents]
    try:
        for i, (first, first_strat) in enumerate(fighters):
            start = i + 1
            for second, second_strat in fighters[start:]:
                print(
                    "* Battle *",
                    first.describe(),
                    "vs.",
                    second.describe(),
                    "now fight!",
                    sep="\n",
                )
                duel = ((first, first_strat), (second, second_strat))
                for creature, strat in duel:
                    if not strat.is_valid(creature):
                        raise InvalidStrategyError(creature.name, strat.name)
                    print(*strat.act(creature), sep="\n")
    except InvalidStrategyError as error:
        print(f"Battle error, aborting tournament: {error}")


def main() -> None:
    strength = StrengthFactory()
    sea = SeaFactory()
    healing = HealingCreatureFactory()
    transform = TransformCreatureFactory()

    normal = NormalStrategy()
    aggressive = AggressiveStrategy()
    defensive = DefensiveStrategy()

    tournaments: list[tuple[str, str, list[Opponent]]] = [
        (
            "Tournament 0 (basic)",
            "[ (Alcides+Normal), (Healing+Defensive) ]",
            [(strength, normal), (healing, defensive)],
        ),
        (
            "Tournament 1 (error)",
            "[ (Alcides+Aggressive), (Healing+Defensive) ]",
            [(strength, aggressive), (healing, defensive)],
        ),
        (
            "Tournament 2 (multiple)",
            "[ (Ino+Normal), (Healing+Defensive), (Transform+Aggressive) ]",
            [(sea, normal), (healing, defensive), (transform, aggressive)],
        ),
    ]
    for title, roster, opponents in tournaments:
        print(title, roster, sep="\n")
        battle(opponents)
        print()


if __name__ == "__main__":
    main()
