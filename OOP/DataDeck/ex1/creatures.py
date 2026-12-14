from ex0.creatures import Creature

from .capability import HealCapability, TransformCapability


class Zagreus(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Zagreus", "Wild")

    def attack(self) -> str:
        if self.transformed:
            return f"{self.name} performs a goring charge!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        if not self.transformed:
            self._transformed = True
            return f"{self.name} shifts into a bull!"
        return f"{self.name} already is a bull."

    def revert(self) -> str:
        if self.transformed:
            self._transformed = False
            return f"{self.name} returns to his true form."
        return f"{self.name} already is in his true form."


class Dionysus(Creature, TransformCapability):
    def __init__(self) -> None:
        super().__init__("Dionysus", "Wild/Divine")

    def attack(self) -> str:
        if self.transformed:
            return f"{self.name} unleashes divine frenzy!"
        return f"{self.name} attacks normally."

    def transform(self) -> str:
        if not self.transformed:
            self._transformed = True
            return f"{self.name} becomes a roaring lion!"
        return f"{self.name} already is a lion."

    def revert(self) -> str:
        if self.transformed:
            self._transformed = False
            return f"{self.name} sheds his lion form."
        return f"{self.name} already is in his godly form."


class Asclepius(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Asclepius", "Healing")

    def attack(self) -> str:
        return f"{self.name} uses Serpent Staff!"

    def heal(self, target: object | None = None) -> str:
        return f"{self.name} heals {target or 'himself'} for a small amount."


class Ophiuchus(Creature, HealCapability):
    def __init__(self) -> None:
        super().__init__("Ophiuchus", "Healing/Divine")

    def attack(self) -> str:
        return f"{self.name} uses Starfall Venom!"

    def heal(self, target: object | None = None) -> str:
        return (
            f"{self.name} heals "
            f"{target or 'himself'} for a large amount"
            f" and raises the fallen."
        )
