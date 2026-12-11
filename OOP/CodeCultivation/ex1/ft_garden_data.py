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
        self.name = name
        self.height = height
        self.age = age

    def __str__(self) -> str:
        return (
            f"{Ui.BOLD}{Ui.MAGENTA}{self.name}{Ui.RESET}: "
            f"{Ui.GREEN}{self.height}cm{Ui.RESET}, "
            f"{Ui.YELLOW}{self.age} days old{Ui.RESET}"
        )

    def show(self) -> None:
        print(self)


if __name__ == "__main__":
    ui = Ui()
    ui.header("The Book of the Generations")
    plants: list[Plant] = [
        Plant("Lilith", 10, 10),
        Plant("Rose of Sharon", 20, 10),
        Plant("Fig", 312, 323912),
    ]
    for plant in plants:
        plant.show()
