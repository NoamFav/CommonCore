def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    return temp


def test_temperature() -> None:

    for temp in ("25", "abc", "100", "-50"):
        try:
            print(f'Input data is "{temp}"')
            result = input_temperature(temp)
            print(f"Temperature is now {result}°C")
        except ValueError as err:
            print(f"Caught {err.__class__.__name__}: {err}")

    print("All test completed -- Found no evidence of a crash yet")


if __name__ == "__main__":
    print("=== Garden Temperature Check ===")
    test_temperature()
