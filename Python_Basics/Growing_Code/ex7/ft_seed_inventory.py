def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    print(f'ft_seed_inventory("{seed_type}", {quantity}, "{unit}")')
    if unit == "packets":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} available")
    elif unit == "grams":
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} total")
    elif unit == "area":
        print(f"{seed_type.capitalize()} seeds: "
              f"covers {quantity} square meters")
        
# ft_seed_inventory("fraise", 5, "grams")