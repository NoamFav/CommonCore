def recursive(i: int, n: int) -> None:

    if i <= n:
        print(f"Day {i}")
        recursive(i + 1, n)


def ft_count_harvest_recursive() -> None:

    recursive(1, int(input("Days until harvest: ")))
    print("Harvest time!")
