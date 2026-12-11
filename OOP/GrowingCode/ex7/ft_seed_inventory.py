def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:

    s = f"{seed_type.capitalize()} seeds: "
    if unit == "packets":
        print(f"{s}{quantity} packets available")
    elif unit == "grams":
        print(f"{s}{quantity} grams total")
    elif unit == "area":
        print(f"{s}covers {quantity} square meters")
    else:
        print("Unknown unit type")
