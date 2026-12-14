from ex0 import CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.capability import HealCapability, TransformCapability


def test_healing(factory: CreatureFactory) -> None:
    print("Testing Creature with healing capability")
    stages = (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    )
    for label, creature in stages:
        print(f"{label}:")
        if not isinstance(creature, HealCapability):
            print(f"{creature} has no healing capability")
            continue
        print(creature.describe())
        print(creature.attack())
        print(creature.heal())


def test_transform(factory: CreatureFactory) -> None:
    print("Testing Creature with transform capability")
    stages = (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    )
    for label, creature in stages:
        print(f"{label}:")
        if not isinstance(creature, TransformCapability):
            print(f"{creature} has no transform capability")
            continue
        print(creature.describe())
        print(creature.attack())
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def main() -> None:
    test_healing(HealingCreatureFactory())
    test_transform(TransformCreatureFactory())


if __name__ == "__main__":
    main()
