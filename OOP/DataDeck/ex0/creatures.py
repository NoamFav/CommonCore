from abc import ABC, abstractmethod


class Creature(ABC):
    def __init__(self, name: str, ctype: str) -> None:
        super().__init__()
        self.name = name
        self.ctype = ctype

    def __str__(self) -> str:
        return self.name

    def describe(self) -> str:
        return f"{self.name} is a {self.ctype} type Creature"

    @abstractmethod
    def attack(self) -> str: ...

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, name: str) -> None:
        if not name.strip():
            raise ValueError("Name can't be empty.")
        self._name = name

    @property
    def ctype(self) -> str:
        return self._ctype

    @ctype.setter
    def ctype(self, ctype: str) -> None:
        if not ctype.strip():
            raise ValueError("Type can't be empty.")
        self._ctype = ctype


class Alcides(Creature):
    def __init__(self) -> None:
        super().__init__("Alcides", "Strength")

    def attack(self) -> str:
        return f"{self.name} uses Serpent Strangle!"


class Heracles(Creature):
    def __init__(self) -> None:
        super().__init__("Heracles", "Strength/Divine")

    def attack(self) -> str:
        return f"{self.name} uses Lion-Hide Club!"


class Ino(Creature):
    def __init__(self) -> None:
        super().__init__("Ino", "Sea")

    def attack(self) -> str:
        return f"{self.name} uses Scorched Harvest!"


class Leucothea(Creature):
    def __init__(self) -> None:
        super().__init__("Leucothea", "Sea/Divine")

    def attack(self) -> str:
        return f"{self.name} uses Seafoam Veil!"
