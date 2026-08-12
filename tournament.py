from itertools import combinations
from ex0 import CreatureFactory, FlameFactory, AquaFactory
from ex0.creatures import Creature
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import (
    NormalStrategy,
    AggressiveStrategy,
    DefensiveStrategy,
    BattleStrategy,
    InvalidStrategyError,
)

Opponent = tuple[CreatureFactory, BattleStrategy]


def family_label(factory: CreatureFactory) -> str:
    if isinstance(factory, HealingCreatureFactory):
        return "Healing"
    if isinstance(factory, TransformCreatureFactory):
        return "Transform"
    return factory.create_base().name


def entrant_tags(opponents: list[Opponent]) -> str:
    tags = [
        f"({family_label(factory)}+"
        f"{strategy.__class__.__name__.replace('Strategy', '')})"
        for factory, strategy in opponents
    ]
    return (f"[ {', '.join(tags)} ]")


def run_bout(
    pair_a: tuple[Creature, BattleStrategy],
    pair_b: tuple[Creature, BattleStrategy],
) -> None:
    creature_a, strategy_a = pair_a
    creature_b, strategy_b = pair_b

    print("* Battle *")
    print(creature_a.describe())
    print("vs.")
    print(creature_b.describe())
    print("now fight!")

    for line in strategy_a.act(creature_a):
        print(line)
    for line in strategy_b.act(creature_b):
        print(line)


def run_tournament(tournament_id: int, opponents:
                   list[Opponent], label: str = "") -> None:
    title = f"Tournament {tournament_id}"
    if label:
        title = f"{title} ({label})"
    print(title)
    print(entrant_tags(opponents))

    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    roster = [(factory.create_base(), strategy) for factory,
              strategy in opponents]

    try:
        for pair_a, pair_b in combinations(roster, 2):
            run_bout(pair_a, pair_b)
    except InvalidStrategyError as error:
        print(f"Battle error, aborting tournament: {error}")


def main() -> None:
    run_tournament(0, [
        (FlameFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
    ], "basic")

    print()

    run_tournament(1, [
        (FlameFactory(), AggressiveStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
    ], "error")

    print()

    run_tournament(2, [
        (AquaFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy()),
    ], "multiple")


if __name__ == "__main__":
    main()
