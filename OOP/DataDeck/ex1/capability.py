from abc import ABC, abstractmethod


class HealCapability(ABC):
    def __init__(self) -> None:
        super().__init__()

    @abstractmethod
    def heal(self, target: object | None = None) -> str: ...


class TransformCapability(ABC):
    def __init__(self) -> None:
        super().__init__()
        self._transformed = False

    @abstractmethod
    def transform(self) -> str: ...

    @abstractmethod
    def revert(self) -> str: ...

    @property
    def transformed(self) -> bool:
        return self._transformed
