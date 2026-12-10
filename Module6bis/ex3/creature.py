from abc import ABC, abstractmethod


class Creature(ABC):
    """Any entity of the combat sandbox: a name, a type and an attack."""

    def __init__(self, name: str, creature_type: str) -> None:
        self.name = name
        self.creature_type = creature_type

    @abstractmethod
    def attack(self) -> str:
        """Describe the attack of this creature."""

    def describe(self) -> str:
        """Standard description, the same for every creature."""
        return f"{self.name} is a {self.creature_type} type Creature"
