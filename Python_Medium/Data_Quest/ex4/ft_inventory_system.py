import sys


def main() -> None:
    inventory: dict[str, int] = {}

    print("=== Inventory System Analysis ===")
    for parametre in sys.argv[1:]:
        if ":" not in parametre:
            print(f"Error - invalid parameter '{parametre}'")
            continue

        item, quantity_text = parametre.split(":", 1)
        if len(item) == 0:
            print(f"Error - invalide parameter '{parametre}'")
            continue
        try:
            quantity: int = int(quantity_text)
        except ValueError as error:
            print(f"quantity error for '{item}: {error}")
            continue

        if quantity < 0:
            print(f"Quantity error fot '{item}': quantity cannot be negative")
            continue

        if item in inventory:
            print(f"Redundant item '{item}' - discarding")
            continue
        inventory.update({item: quantity})

    print(f"Got inventory: {inventory}")
    if len(inventory) == 0:
        print("No items in inventory.")
        return
    items: list[str] = list(inventory.keys())
    print(f"Item list: {items}")

    total_quantity: int = sum(inventory.values())
    print(f"Total quantity of the {len(items)} items: {total_quantity}")

    for item, quantity in inventory.items():
        percentage = round(quantity / total_quantity * 100, 1)
        print(f"Item {item} represents {percentage}%")

    most_abundant_item: str = items[0]
    least_abundant_item: str = items[0]

    for item, quantity in inventory.items():
        if quantity > inventory[most_abundant_item]:
            most_abundant_item = item
        if quantity < inventory[least_abundant_item]:
            least_abundant_item = item

    print(f"Item most abundant: {most_abundant_item} "
          f"with quantity {inventory[most_abundant_item]}")

    print(f"Item least abundant: {least_abundant_item} "
          f"with quantity {inventory[least_abundant_item]}")

    inventory.update({"magic_item": 1})
    print(f"Updated inventory: {inventory}")


if __name__ == "__main__":
    main()
