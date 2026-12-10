"""Light validator: it opens the spellbook only when it needs it."""


def validate_ingredients(ingredients: str) -> str:
    """Return the ingredients followed by VALID or INVALID."""
    # Imported here, when the function runs, and not at the top of the
    # file: by then light_spellbook is fully loaded, so nothing explodes.
    from .light_spellbook import light_spell_allowed_ingredients

    words = ingredients.lower().replace(",", " ").split()
    for allowed in light_spell_allowed_ingredients():
        if allowed in words:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
