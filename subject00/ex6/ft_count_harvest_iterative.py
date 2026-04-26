#!/usr/bin/env python3

def  ft_count_harvest_iterative():
    count = 1
    days = int(input("Days until harvest: "))
    while count <= days:
        print(f"Day {count}")
        count += 1
    print("Harvest time!")

ft_count_harvest_iterative()