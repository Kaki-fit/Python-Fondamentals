import alchemy.transmutation


rac = alchemy.transmutation.recipes
print("=== Transmutation 1 ===")
print("Import transmutation module directly")
print(f"Testing lead to gold: "
      f"Recipe transmuting Lead to Gold: {rac.lead_to_gold()}")
