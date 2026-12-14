from ex0 import CreatureFactory, SeaFactory, StrengthFactory


def test_factory(factory: CreatureFactory) -> None:
    print("Testing factory")

    base = factory.create_base()
    print(base.describe())
    print(base.attack())

    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())


def battle(fact1: CreatureFactory, fact2: CreatureFactory) -> None:
    print("Testing battle")

    creature1 = fact1.create_base()
    creature2 = fact2.create_base()

    print(creature1.describe())
    print("vs.")
    print(creature2.describe())

    print("fight!")
    print(creature1.attack())
    print(creature2.attack())


def main() -> None:
    strength_factory = StrengthFactory()
    sea_factory = SeaFactory()

    test_factory(strength_factory)
    test_factory(sea_factory)
    battle(strength_factory, sea_factory)


if __name__ == "__main__":
    main()
