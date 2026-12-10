"""The grimoire: only the light pair goes through the front door.

The dark pair is never imported here. If it were, every import of the
grimoire would explode, the light spells included.
"""

from .light_spellbook import light_spell_allowed_ingredients
from .light_spellbook import light_spell_record

__all__ = ["light_spell_allowed_ingredients", "light_spell_record"]
