from abc import ABC, abstractmethod
from typing import cast
from ex0.creatures import Creature
from ex1 import HealCapability, TransformCapability


class InvalidStrategyError(Exception):
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        pass

    def _guard(self, creature: Creature, strategy_label: str) -> None:
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"'{creature.name}' cannot use the {strategy_label} strategy"
            )


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return True

    def act(self, creature: Creature) -> list[str]:
        self._guard(creature, "normal")
        return [creature.attack()]


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> list[str]:
        self._guard(creature, "aggressive")
        shifter = cast(TransformCapability, creature)
        return [shifter.transform(), creature.attack(), shifter.revert()]


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> list[str]:
        self._guard(creature, "defensive")
        healer = cast(HealCapability, creature)
        return [creature.attack(), healer.heal()]
