class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        GardenError.__init__(self, message)


def wilting_tomato() -> None:
    raise PlantError("The tomato plant is wilting!")


def empty_tank() -> None:
    raise WaterError("Not enough water in the tank!")


def test_specific_errors() -> None:
    for situation, error in (
        (wilting_tomato, PlantError),
        (empty_tank, WaterError),
    ):
        print(f"Testing {error.__name__}...")
        try:
            situation()
        except error as e:
            print(f"Caught {error.__name__}: {e}")


def test_garden_errors() -> None:
    print("Testing catching all garden errors...")
    for situation in (wilting_tomato, empty_tank):
        try:
            situation()
        except GardenError as e:
            print(f"Caught GardenError: {e}")


if __name__ == "__main__":
    print("=== Custom Garden Errors Demo ===")
    test_specific_errors()
    test_garden_errors()
    print("Custom error operation sir, ready to fire them!!")
