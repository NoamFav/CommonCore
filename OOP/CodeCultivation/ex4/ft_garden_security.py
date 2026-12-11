class Ui:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    ITALIC = "\033[3m"

    RED = "\033[38;5;203m"
    GREEN = "\033[38;5;114m"
    YELLOW = "\033[38;5;221m"
    BLUE = "\033[38;5;111m"
    MAGENTA = "\033[38;5;176m"
    CYAN = "\033[38;5;80m"
    GREY = "\033[38;5;245m"

    def paint(self, text: str, style: str) -> str:
        return f"{style}{text}{self.RESET}"

    def header(self, title: str) -> None:
        print(self.paint(f"═══ {title} ═══", self.BOLD + self.GREEN))

    def section(self, title: str) -> None:
        print(self.paint(f"▸ {title}", self.BOLD + self.CYAN))

    def note(self, text: str) -> None:
        print(self.paint(f"[{text}]", self.DIM + self.ITALIC + self.GREY))

    def error(self, text: str) -> None:
        print(self.paint(text, self.BOLD + self.RED))


class Plant:
    _ui = Ui()

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height if self._validate(height, "Height") else 0.0
        self._age = age if self._validate(age, "Age") else 0

    def __str__(self) -> str:
        return (
            f"{Ui.BOLD}{Ui.MAGENTA}{self._name}{Ui.RESET}: "
            f"{Ui.GREEN}{self._height}cm{Ui.RESET}, "
            f"{Ui.YELLOW}{self._age} days old{Ui.RESET}"
        )

    def show(self) -> None:
        print(self)

    def grow(self, rate: float) -> None:
        if self._validate(rate, "Height"):
            self._height = round(self._height + rate, 1)

    def age(self, days: int) -> None:
        if self._validate(days, "Age"):
            self._age += days

    def _validate(self, value: float, name: str) -> bool:
        if value < 0:
            self._ui.error(
                f"{self._name}: Error, {name} can't be negative ({value})"
            )
            self._ui.error(
                f"The flaming sword turns every way: {name} update rejected"
            )
            return False
        return True

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> bool:
        if self._validate(height, "Height"):
            self._height = height
            return True
        return False

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int) -> bool:
        if self._validate(age, "Age"):
            self._age = age
            return True
        return False


if __name__ == "__main__":
    ui = Ui()
    ui.header("East of Eden")
    plant = Plant("Lilith", 20, 1210)
    print(f"{ui.paint('Brought forth:', Ui.BOLD + Ui.BLUE)} {plant}")
    print()

    ui.section("Valid updates")
    if plant.set_height(25.0):
        print(ui.paint(f"Height updated: {plant.get_height()}cm", Ui.GREEN))
    if plant.set_age(30):
        print(ui.paint(f"Age updated: {plant.get_age()} days old", Ui.GREEN))
    print()

    ui.section("Invalid updates")
    plant.set_height(-21)
    plant.set_age(-10)
    print()

    print(f"{ui.paint('Current state:', Ui.BOLD)} {plant}")
