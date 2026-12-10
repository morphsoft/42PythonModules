"""Alembic 1: go through the alchemy package interface."""

import alchemy

print("=== Alembic 1 ===")
print("Accessing the alchemy module using 'import alchemy'")
print(f"Testing create_air: {alchemy.create_air()}")
print("Now show that not all functions can be reached")
print("This will raise an exception!")
print("Testing the hidden create_earth: ", end="", flush=True)
# __init__.py never brought create_earth in: AttributeError on purpose
print(f"{alchemy.create_earth()}")
