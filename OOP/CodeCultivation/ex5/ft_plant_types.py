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

    def grow(self, rate: float) -> bool:
        if self._validate(rate, "Height"):
            self._height = round(self._height + rate, 1)
            return True
        return False

    def age(self, days: int) -> bool:
        if self._validate(days, "Age"):
            self._age += days
            return True
        return False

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


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str,
        bloomed: bool = False,
    ) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = bloomed

    def __str__(self) -> str:
        status = (
            f"{Ui.BOLD}{Ui.BLUE}is blooming beautifully!{Ui.RESET}"
            if self._bloomed
            else f"{Ui.GREY}has not bloomed yet{Ui.RESET}"
        )
        return (
            f"{super().__str__()}\n"
            f"{Ui.GREY}Color:{Ui.RESET} {Ui.CYAN}{self._color}{Ui.RESET}\n"
            f"{Ui.BOLD}{self._name}{Ui.RESET} {status}"
        )

    def bloom(self) -> None:
        if not self._bloomed:
            self._bloomed = True


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter

    def __str__(self) -> str:
        return (
            f"{super().__str__()}\n"
            f"{Ui.GREY}Trunk diameter:{Ui.RESET} "
            f"{Ui.CYAN}{self._trunk_diameter}cm{Ui.RESET}"
        )

    def produce_shade(self) -> None:
        print(
            f"Tree {Ui.BOLD}{self._name}{Ui.RESET} now produces a shade of "
            f"{Ui.GREEN}{self._height}cm{Ui.RESET} long and "
            f"{Ui.CYAN}{self._trunk_diameter}cm{Ui.RESET} wide"
        )


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int, harvest_season: str
    ) -> None:
        super().__init__(name, height, age)
        self._harvest_season = harvest_season
        self._nutritional_value = 0

    def __str__(self) -> str:
        return (
            f"{super().__str__()}\n"
            f"{Ui.GREY}Harvest season:{Ui.RESET} "
            f"{Ui.CYAN}{self._harvest_season}{Ui.RESET}\n"
            f"{Ui.GREY}Nutritional value:{Ui.RESET} "
            f"{Ui.BOLD}{Ui.GREEN}{self._nutritional_value}{Ui.RESET}"
        )

    def grow(self, rate: float) -> bool:
        if super().grow(rate):
            if rate and rate % 10 == 0:
                self._nutritional_value += 10
            self._nutritional_value += 1
            return True
        return False

    def age(self, days: int) -> bool:
        if super().age(days):
            if days and days % 10 == 0:
                self._nutritional_value += 10
            self._nutritional_value += 1
            return True
        return False


if __name__ == "__main__":
    ui = Ui()
    ui.header("After His Kind")

    ui.section("Flower")
    flower = Flower("Rose of Sharon", 20, 30, "Black")
    flower.show()
    ui.note("asking the rose to bloom")
    flower.bloom()
    flower.show()
    print()

    ui.section("Tree")
    tree = Tree("Knowledge of Good and Evil", 1500, 36500, 130)
    tree.show()
    ui.note("asking the forbidden tree to produce shade")
    tree.produce_shade()
    print()

    ui.section("Vegetable")
    veg = Vegetable("Apple", 5, 8, "Spring")
    veg.show()
    ui.note("make thy apple grow and age for 10 days")
    veg.age(10)
    veg.grow(0.2)
    veg.show()
    print()

    ui.section("Rejected updates")
    veg.grow(-3)
    veg.age(-1)
    veg.show()
