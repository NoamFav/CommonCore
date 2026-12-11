class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


def test_watering_system(plants: list[str]) -> None:
    try:
        print("Opening watering system")
        for plant in plants:
            water_plant(plant)
    except PlantError as err:
        print(f"Caught {err.__class__.__name__}: {err}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system")


if __name__ == "__main__":
    print("=== Garden Watering System ===\n")

    print("Testing valid plants...")
    valid = ["Tomato", "Carrots", "Cookies"]
    test_watering_system(valid)

    print("\nTesting invalid plants...")
    invalid = ["Cookies", "maggots", "Brocoli"]
    test_watering_system(invalid)

    print(
        "Cleanup appears omnipresent, and reports error yet continue course!\n"
        "Beautiful Sir"
    )
