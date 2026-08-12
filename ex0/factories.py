from abc import ABC, abstractmethod
from .creatures import Creature, Cinderpup, Blazehorn, Droplet, Tidalfin


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass


class FlameFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Cinderpup()

    def create_evolved(self) -> Creature:
        return Blazehorn()


class AquaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Droplet()

    def create_evolved(self) -> Creature:
        return Tidalfin()
