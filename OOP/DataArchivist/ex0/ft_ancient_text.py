import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery ===")
    path = sys.argv[1]
    print(f"Accessing file '{path}'")
    try:
        file: typing.IO[str] = open(path)
    except OSError as err:
        print(f"Error opening file '{path}': {err}")
        return
    print("---")
    print(file.read(), end="")
    print("---")
    file.close()
    print(f"File '{path}' closed.")


if __name__ == "__main__":
    main()
