def ft_count_harvest_recursive():
    def recursive(j, total):
        if j > total:
            print("Harvest time!")
        else:
            print(f"Day {j}")
            recursive(j + 1, total)
    total = int(input("Days until harvest: "))
    recursive(1, total)
