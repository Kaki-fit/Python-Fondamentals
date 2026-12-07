from elements import fire_element, water_element
from alchemy.elements import create_air, create_earth


def healing_potion() -> str:
    return (f"Strength potion brewed with '{create_earth()}'"
            f" and '{create_air()}'")


def strength_potion() -> str:
    return (f"Strength potion brewed with '{fire_element()}'"
            f" and '{water_element()}'")
