def ft_seed_inventory(seed_type: str, quantity: int, unity: str) -> None:
    seed: str = seed_type.capitalize()

    match unity:
        case "packets":
            print(f"{seed} seeds: {quantity} packets available")
        case "grams":
            print(f"{seed} seeds: {quantity} grams total")
        case "area":
            print(f"{seed} seeds: covers {quantity} square meters")
        case _:
            print("Unknown unit type")
