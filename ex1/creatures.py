from abc import ABC
from ex0.creatures import Creature
from .capabilities import HealCapability, TransformCapability


class AbstractHealCreature(Creature, HealCapability, ABC):
    pass


class AbstractTransformCreature(Creature, TransformCapability, ABC):
    def attack(self) -> str:
        if self.transformed:
            return (f"{self.name} lands an empowered strike!")
        return (f"{self.name} attacks in its base form.")


class Mossbud(AbstractHealCreature):
    def __init__(self) -> None:
        super().__init__("Mossbud", "Grass")

    def attack(self) -> str:
        return (f"{self.name} lashes out with a Vine Snap!")

    def heal(self, target: str | None = None) -> str:
        return (f"{self.name} mends a scratch or two.")


class Thornqueen(AbstractHealCreature):
    def __init__(self) -> None:
        super().__init__("Thornqueen", "Grass/Fairy")

    def attack(self) -> str:
        return (f"{self.name} strikes with a Bramble Waltz!")

    def heal(self, target: str | None = None) -> str:
        return (f"{self.name} restores the whole party's vigor.")


class Glimmerfox(AbstractTransformCreature):
    def __init__(self) -> None:
        super().__init__("Glimmerfox", "Normal")
        self.transformed = False

    def transform(self) -> str:
        self.transformed = True
        return (f"{self.name} sharpens into its glinting form!")

    def revert(self) -> str:
        self.transformed = False
        return (f"{self.name} settles back to normal.")


class Stormfang(AbstractTransformCreature):
    def __init__(self) -> None:
        super().__init__("Stormfang", "Normal/Dragon")
        self.transformed = False

    def attack(self) -> str:
        if self.transformed:
            return f"{self.name} rips through with a Storm Fang combo!"
        return (f"{self.name} attacks in its base form.")

    def transform(self) -> str:
        self.transformed = True
        return (f"{self.name} surges into its draconic battle form!")

    def revert(self) -> str:
        self.transformed = False
        return (f"{self.name} calms back into its usual shape.")
