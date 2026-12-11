import sys

if __name__ == "__main__":
    print("=== Inventory System Analysis ===")

    inventory: dict[str, int] = {}
    for arg in sys.argv[1:]:
        try:
            name, qty = arg.split(":")
        except ValueError:
            print(f"Error - invalid parameter '{arg}'")
            continue
        if name in inventory.keys():
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            inventory.update({name: int(qty)})
        except ValueError as e:
            print(f"Quantity error for '{name}': {e}")

    total_item = len(inventory.keys())
    total_count = sum(inventory.values())

    if total_item != 0 and total_count != 0:
        print(f"Got inventory: {inventory}")
        print(f"Item list: {list(inventory.keys())}")
        print(f"Total quantity of the {total_item} items: {total_count}")

        for item in inventory.keys():
            percent = round(inventory[item] / total_count * 100, 1)
            print(f"Item {item} represents {percent}%")

        most = least = list(inventory.keys())[0]
        for item in inventory.keys():
            if inventory[item] > inventory[most]:
                most = item
            if inventory[item] < inventory[least]:
                least = item
        print(f"Item most abundant: {most} with quantity {inventory[most]}")
        print(f"Item least abundant: {least} with quantity {inventory[least]}")
    else:
        print("Inventory is empty")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")
