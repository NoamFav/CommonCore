import sys

if __name__ == "__main__":
    print("=== Command Quest ===")
    args = sys.argv
    n = len(args)
    i = 1
    print(f"Program name: {args[0]}")
    if n == 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {n - 1}")
        for arg in args[1:]:
            print(f"Argument {i}: {arg}")
            i += 1
    print(f"Total arguments: {n}")
