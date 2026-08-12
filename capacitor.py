from ex1 import HealingCreatureFactory, TransformCreatureFactory


def run_healing_demo() -> None:
    print("Testing Creature with healing capability")
    factory = HealingCreatureFactory()

    for label, creature in (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ):
        print(f"{label}:")
        print(creature.describe())
        print(creature.attack())
        print(creature.heal())


def run_transform_demo() -> None:
    print("Testing Creature with transform capability")
    factory = TransformCreatureFactory()

    for label, creature in (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ):
        print(f"{label}:")
        print(creature.describe())
        print(creature.attack())
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def main() -> None:
    run_healing_demo()
    print()
    run_transform_demo()


if __name__ == "__main__":
    main()
