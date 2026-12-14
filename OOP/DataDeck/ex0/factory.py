from abc import ABC, abstractmethod

from .creatures import Alcides, Creature, Heracles, Ino, Leucothea


class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature: ...

    @abstractmethod
    def create_evolved(self) -> Creature: ...


class StrengthFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Alcides()

    def create_evolved(self) -> Creature:
        return Heracles()


class SeaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Ino()

    def create_evolved(self) -> Creature:
        return Leucothea()
