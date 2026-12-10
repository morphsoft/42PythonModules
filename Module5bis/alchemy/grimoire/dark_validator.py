"""Dark validator: it imports the spellbook at the top, closing a cycle."""
from .dark_spellbook import dark_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    """Return the ingredients followed by VALID or INVALID."""
    words = ingredients.lower().replace(",", " ").split()
    for allowed in dark_spell_allowed_ingredients():
        if allowed in words:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
