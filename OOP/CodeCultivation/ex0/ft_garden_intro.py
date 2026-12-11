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


def garden_intro(name: str, plant: str, height: int, age: int) -> None:
    ui = Ui()
    ui.header(f"Welcome to {name}")
    ui.section(f"Plant: {plant}")
    ui.section(f"Height: {height}cm")
    ui.section(f"Age: {age} days")
    ui.header("Behold, It Was Very Good")


if __name__ == "__main__":
    name: str = "Eden"
    plant: str = "Lilith"
    height: int = 23
    age: int = 1231
    garden_intro(name, plant, height, age)
