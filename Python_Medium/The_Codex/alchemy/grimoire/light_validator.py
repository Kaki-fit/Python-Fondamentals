from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredient: str) -> str:
    compare: list[str] = light_spell_allowed_ingredients()
    if any(x in ingredient.lower() for x in compare):
        return f"{ingredient} - VALID"
    return f"{ingredient} - INVALID"
