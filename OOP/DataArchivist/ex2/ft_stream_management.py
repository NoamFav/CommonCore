import sys
import typing


def main() -> None:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return
    print("=== Cyber Archives Recovery & Preservation ===")
    path = sys.argv[1]
    print(f"Accessing file '{path}'")
    try:
        file: typing.IO[str] = open(path)
    except OSError as err:
        print(f"[STDERR] Error opening file '{path}': {err}", file=sys.stderr)
        return
    content = file.read()
    print("---")
    print(content, end="")
    print("---")
    file.close()
    print(f"File '{path}' closed.")

    print("Transform data:")
    transformed = content.replace("\n", "#\n")
    print("---")
    print(transformed, end="")
    print("---")
    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    name = sys.stdin.readline()
    name = name.strip("\n")
    if name == "":
        print("Not saving data.")
    else:
        print(f"Saving data to '{name}'")
        try:
            out: typing.IO[str] = open(name, "w")
        except OSError as err:
            print(
                f"[STDERR] Error opening file '{name}': {err}", file=sys.stderr
            )
            print("Data not saved.")
            return
        out.write(transformed)
        out.close()
        print(f"Data saved in file '{name}'.")


if __name__ == "__main__":
    main()
