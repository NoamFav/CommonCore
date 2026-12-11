def garden_operations(operation_number: int) -> None:
    match operation_number:
        case 0:
            int("abc")
        case 1:
            _ = 20 / 0
        case 2:
            open("/42/42.txt")
        case 3:
            _ = "42" + True  # type: ignore[operator] # Intended error
        case _:
            return


def test_error_types() -> None:
    for op in (0, 1, 2, 3, 4):
        print(f"Testing operation {op}...")
        try:
            garden_operations(op)
        except (
            ValueError,
            ZeroDivisionError,
            FileNotFoundError,
            TypeError,
        ) as e:
            print(f"Caught {e.__class__.__name__}: {e}")
        else:
            print("Operation completed successfully")
    print("<from code> Im still standing !")


if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
