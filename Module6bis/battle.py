from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory


def test_factory(factory: CreatureFactory) -> None:
    """Create the base then the evolved creature; describe and attack."""
    print("Testing factory")
    base = factory.create_base()
    print(base.describe())
    print(base.attack())
    evolved = factory.create_evolved()
    print(evolved.describe())
    print(evolved.attack())


def test_battle(first: CreatureFactory, second: CreatureFactory) -> None:
    """Make the base creatures of two families fight."""
    print("Testing battle")
    fighter = first.create_base()
    opponent = second.create_base()
    print(fighter.describe())
    print(" vs.")
    print(opponent.describe())
    print(" fight!")
    print(fighter.attack())
    print(opponent.attack())


def main() -> None:
    """Test both factories, then a battle between their base creatures."""
    flame = FlameFactory()
    transform = TransformCreatureFactory()
    test_factory(flame)
    print()
    test_factory(transform)
    print()
    test_battle(flame, transform)


if __name__ == "__main__":
    main()
