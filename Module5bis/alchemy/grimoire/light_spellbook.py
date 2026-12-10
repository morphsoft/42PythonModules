"""Light spellbook: it asks the light validator before recording."""

from .light_validator import validate_ingredients


def light_spell_allowed_ingredients() -> list[str]:
    """Return the ingredients allowed for light magic."""
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name: str, ingredients: str) -> str:
    """Record the spell only if the validator says VALID."""
    verdict = validate_ingredients(ingredients)
    if verdict.endswith("INVALID"):
        return f"Spell rejected: {spell_name} ({verdict})"
    return f"Spell recorded: {spell_name} ({verdict})"
