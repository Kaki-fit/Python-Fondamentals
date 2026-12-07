from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    return ["sonic", "deadpool", "goku", "rick"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    result: str = validate_ingredients(ingredients)
    if result.endswith("VALID"):
        return f"Spell recorded: {spell_name}({result})"
    return f"Spell rejected: {spell_name} ({result})"
