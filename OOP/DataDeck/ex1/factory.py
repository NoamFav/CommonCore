from ex0 import CreatureFactory
from ex0.creatures import Creature

from .creatures import Asclepius, Dionysus, Ophiuchus, Zagreus


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Asclepius()

    def create_evolved(self) -> Creature:
        return Ophiuchus()


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Zagreus()

    def create_evolved(self) -> Creature:
        return Dionysus()
