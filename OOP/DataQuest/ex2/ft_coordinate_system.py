import math


def get_player_pos() -> tuple[float, ...]:
    while True:
        raw = input("Enter new coordinates as floats in format 'x,y,z': ")
        try:
            x, y, z = raw.split(",")
        except ValueError:
            print("Invalid syntax")
            continue
        coords: tuple[float, ...] = ()
        for part in (x, y, z):
            try:
                coords = coords + (float(part),)
            except ValueError as e:
                print(f"Error on parameter '{part.strip()}': {e}")
                break
        else:
            return coords


if __name__ == "__main__":
    print("=== Game Coordinate System ===")
    print("\nGet a first set of coordinates")
    pos1 = get_player_pos()
    x1, y1, z1 = pos1
    d1 = math.sqrt(x1**2 + y1**2 + z1**2)
    print(f"Got a first tuple: {pos1}")
    print(f"It includes: X={x1}, Y={y1}, Z={z1}")
    print(f"Distance to center: {round(d1, 4)}")

    print("\nGet a second set of coordinates")
    pos2 = get_player_pos()
    x2, y2, z2 = pos2
    d2 = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2 + (z2 - z1) ** 2)
    print(f"Distance between the 2 sets of coordinates: {round(d2, 4)}")
