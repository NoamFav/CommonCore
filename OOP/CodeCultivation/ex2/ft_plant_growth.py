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
        self._height = round(self._height, 2)

    def age(self, days: int) -> None:
        self._age += days


def grow_age(plant: Plant, rate: float, days: int = 7) -> None:
    ui = Ui()
    plant.show()
    start = plant._height
    for i in range(days):
        ui.section(f"Day {i + 1}")
        plant.grow(rate)
        plant.age(1)
        plant.show()
    growth = round(plant._height - start, 1)
    print(
        f"{Ui.GREY}Growth this week:{Ui.RESET} "
        f"{Ui.BOLD}{Ui.GREEN}{growth}cm{Ui.RESET}"
    )


if __name__ == "__main__":
    Ui().header("Be Fruitful and Multiply")
    plants: list[Plant] = [
        Plant("Lilith", 10, 10),
        Plant("Rose of Sharon", 20, 10),
        Plant("Fig", 312, 323912),  # malum: apple, or evil
    ]
    grow_age(plants[0], 0.2)
