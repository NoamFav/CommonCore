def input_temperature(temp_str: str) -> int:
    return int(temp_str)


def test_temperature() -> None:

    for temp in ("25", "abc"):
        try:
            print(f'Input data is "{temp}"')
            result = input_temperature(temp)
            print(f"Temperature is now {result}°C")
        except ValueError as err:
            print(f"Caught {err.__class__.__name__}: {err}")

    print("Tests all green, no crash reported, check the hull just in case")


if __name__ == "__main__":
    print("=== Garden Temperature ===")
    test_temperature()
