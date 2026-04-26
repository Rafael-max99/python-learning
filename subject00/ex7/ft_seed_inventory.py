#!/usr/bin/env python3

def ft_seed_inventory(seed_type: str, quantity: int, unit: str)-> None:
    seed_type = seed_type.capitalize()

    packets = "packets available"
    grams = "grams total"
    area = "square meters"
    new_unit = ""

    if unit == "packets":
        new_unit = packets
        print(f"{seed_type} seeds: {quantity} {new_unit}")
    elif unit == "grams":
        new_unit = grams
        print(f"{seed_type} seeds: {quantity} {new_unit}")
    elif unit == "area":
        new_unit = area
        print(f"{seed_type} seeds: covers {quantity} {new_unit}")

ft_seed_inventory("tomato", 15, "packets")
ft_seed_inventory("carrot", 8, "grams")
ft_seed_inventory("lettuce", 12, "area")