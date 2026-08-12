from ex0 import CreatureFactory, FlameFactory, AquaFactory


def showcase_family(factory: CreatureFactory) -> None:
    print("Testing factory")
    for creature in (factory.create_base(), factory.create_evolved()):
        print(creature.describe())
        print(creature.attack())


def opening_clash(factory_a: CreatureFactory,
                  factory_b: CreatureFactory) -> None:
    contender_a = factory_a.create_base()
    contender_b = factory_b.create_base()

    print("Testing battle")
    print(contender_a.describe())
    print("vs.")
    print(contender_b.describe())
    print("fight!")
    print(contender_a.attack())
    print(contender_b.attack())


def main() -> None:
    for factory in (FlameFactory(), AquaFactory()):
        showcase_family(factory)
        print()

    opening_clash(FlameFactory(), AquaFactory())


if __name__ == "__main__":
    main()
