from abc import ABC, abstractmethod


class TransformCapability(ABC):
    """The ability to transform and revert. It is NOT a Creature."""

    def __init__(self) -> None:
        self.transformed = False

    @abstractmethod
    def transform(self) -> str:
        """Enter the transformed state and describe it."""

    @abstractmethod
    def revert(self) -> str:
        """Leave the transformed state and describe it."""
