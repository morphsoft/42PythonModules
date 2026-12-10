"""Creature factories: the only way into the ex3 package.

The concrete creatures stay inside the package. The abstract contracts
(Creature in ex3.creature, TransformCapability in ex3.capability) can be
imported from their own modules to write type hints or isinstance checks,
but they can never build a creature: only a factory can.
"""

from .factory import CreatureFactory, FlameFactory, TransformCreatureFactory

__all__ = ["CreatureFactory", "FlameFactory", "TransformCreatureFactory"]
