from ex3 import CreatureFactory, TransformCreatureFactory
from ex3.capability import TransformCapability
from ex3.creature import Creature


def show_transform(creature: Creature) -> None:
    """Describe, attack, transform, attack again, revert."""
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def test_transform(factory: CreatureFactory) -> None:
    """Run the transform sequence on the base and the evolved creature."""
    print("Testing Creature with transform capability")
    print(" base:")
    show_transform(factory.create_base())
    print(" evolved:")
    show_transform(factory.create_evolved())


def main() -> None:
    """Exercise the transform capability."""
    test_transform(TransformCreatureFactory())


if __name__ == "__main__":
    main()
