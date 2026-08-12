from ex0.factories import CreatureFactory
from .creatures import (
    AbstractHealCreature,
    AbstractTransformCreature,
    Mossbud,
    Thornqueen,
    Glimmerfox,
    Stormfang,
)


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> AbstractHealCreature:
        return Mossbud()

    def create_evolved(self) -> AbstractHealCreature:
        return Thornqueen()


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> AbstractTransformCreature:
        return Glimmerfox()

    def create_evolved(self) -> AbstractTransformCreature:
        return Stormfang()
