import sys


def ft_inventory_system() -> None:
    print(" === Inventory System Analysis === ")
    inventory: dict[str, int] = {}

    for word in sys.argv[1:]:
        parts = word.split(":")
        if len(parts) != 2:
            print(f"Error - invalid parameter '{word}'")
            continue
        name = parts[0]
        if name in inventory:
            print(f"Redundant item '{name}' - discarding")
            continue
        try:
            quantity = int(parts[1])
        except ValueError as error:
            print(f"Quantity error for '{name}': {error}")
            continue
        inventory[name] = quantity
    print(f"Got inventory: {inventory}")

    items = list(inventory.keys())
    print(f"Item list: {items}")

    total = sum(inventory.values())
    print(f"Total quantity of the {len(inventory)} items: {total}")
    if total > 0:
        for name in inventory.keys():
            percent = round(inventory[name] / total * 100, 1)
            print(f"Item {name} represents {percent}%")

    if len(items) > 0:
        most_name = items[0]
        least_name = items[0]
        for name in inventory.keys():
            if inventory[name] > inventory[most_name]:
                most_name = name
            if inventory[name] < inventory[least_name]:
                least_name = name
        print(f"Item most abundant: {most_name} "
              f"with quantity {inventory[most_name]}")
        print(f"Item least abundant: {least_name} "
              f"with quantity {inventory[least_name]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    ft_inventory_system()
