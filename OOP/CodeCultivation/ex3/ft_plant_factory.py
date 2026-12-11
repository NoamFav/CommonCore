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
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age

    def __str__(self) -> str:
        return (
            f"{Ui.BOLD}{Ui.MAGENTA}{self._name}{Ui.RESET}: "
            f"{Ui.GREEN}{self._height}cm{Ui.RESET}, "
            f"{Ui.YELLOW}{self._age} days old{Ui.RESET}"
        )

    def show(self) -> None:
        print(self)

    def grow(self, rate: float) -> None:
        self._height += rate
        self._height = round(self._height, 1)

    def age(self, days: int) -> None:
        self._age += days


if __name__ == "__main__":
    ui = Ui()
    ui.header("The Third Day")
    ui.note(
        "Day 3: Let the earth bring forth grass, the herb yielding seed, "
        "and the fruit tree yielding fruit after his kind"
    )
    plants: list[Plant] = [
        Plant("Lilith", 10, 10),
        Plant("Rose of Sharon", 20, 10),
        Plant("Fig", 312, 323912),  # malum: apple, or evil
        Plant("Lily of the Valley", 49, 21),
        Plant("Tulips", 32, 32),
    ]
    for plant in plants:
        print(ui.paint("Brought forth:", Ui.BOLD + Ui.CYAN), end=" ")
        plant.show()
