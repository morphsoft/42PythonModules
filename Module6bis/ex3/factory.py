from abc import ABC, abstractmethod

from .creature import Creature
from .flame_family import Flameling, Pyrodon
from .transform_family import Morphagon, Shiftling


class CreatureFactory(ABC):
    """Builds the two creatures of one family: base and evolved."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Create the base creature of the family."""

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Create the evolved creature of the family."""


class FlameFactory(CreatureFactory):
    """Builds the Fire family."""

    def create_base(self) -> Creature:
        return Flameling()

    def create_evolved(self) -> Creature:
        return Pyrodon()


class TransformCreatureFactory(CreatureFactory):
    """Builds the transforming family."""

    def create_base(self) -> Creature:
        return Shiftling()

    def create_evolved(self) -> Creature:
        return Morphagon()
