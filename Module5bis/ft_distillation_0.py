"""Distillation 0: reach alchemy/potions.py with 'from ... import ...'."""

from alchemy.potions import healing_potion, strength_potion

print("=== Distillation 0 ===")
print("Direct access to alchemy/potions.py")
print(f"Testing strength_potion: {strength_potion()}")
print(f"Testing healing_potion: {healing_potion()}")
