from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        self.name = name
        self.creature_type = creature_type

    @abstractmethod
    def attack(self) -> str:
        pass

    def describe(self) -> str:
        return (f"{self.name}, a {self.creature_type}-type card,"
                "enters the field.")


class Cinderpup(Creature):
    def __init__(self) -> None:
        super().__init__("Cinderpup", "Fire")

    def attack(self) -> str:
        return (f"{self.name} snaps forward with a Spark Bite!")


class Blazehorn(Creature):
    def __init__(self) -> None:
        super().__init__("Blazehorn", "Fire/Rock")

    def attack(self) -> str:
        return (f"{self.name} charges through with a Magma Ram!")


class Droplet(Creature):
    def __init__(self) -> None:
        super().__init__("Droplet", "Water")

    def attack(self) -> str:
        return (f"{self.name} lets loose a Bubble Jet!")


class Tidalfin(Creature):
    def __init__(self) -> None:
        super().__init__("Tidalfin", "Water")

    def attack(self) -> str:
        return (f"{self.name} slams down with a Riptide Crash!")
