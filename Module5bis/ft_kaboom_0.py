"""Kaboom 0: record a light spell through the grimoire package."""

import alchemy.grimoire

print("=== Kaboom 0 ===")
print("Using grimoire module directly")
spell = alchemy.grimoire.light_spell_record("Fantasy", "Earth, wind and fire")
print(f"Testing record light spell: {spell}")
