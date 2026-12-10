from abc import ABC, abstractmethod

from ex3.capability import TransformCapability
from ex3.creature import Creature


class InvalidStrategyError(Exception):
    """Raised when a creature cannot follow the chosen strategy."""

    def __init__(self, creature: Creature, strategy: str) -> None:
        super().__init__(f"Invalid Creature '{creature.name}' "
                         f"for this {strategy} strategy")


class BattleStrategy(ABC):
    """How a creature behaves when it is its turn in a battle."""

    name = "generic"

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Tell whether the creature can follow this strategy."""

    @abstractmethod
    def act(self, creature: Creature) -> None:
        """Make the creature act. Raise InvalidStrategyError if unfit."""


class NormalStrategy(BattleStrategy):
    """Any creature can follow it: it simply attacks."""

    name = "normal"

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, Creature)

    def act(self, creature: Creature) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(creature, self.name)
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    """For creatures that can transform: transform, attack, revert."""

    name = "aggressive"

    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategyError(creature, self.name)
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())
