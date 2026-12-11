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

    class _Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def __str__(self) -> str:
            return (
                f"{Ui.GREY}Stats:{Ui.RESET} "
                f"{Ui.GREEN}{self._grow}{Ui.RESET} grow, "
                f"{Ui.YELLOW}{self._age}{Ui.RESET} age, "
                f"{Ui.MAGENTA}{self._show}{Ui.RESET} show"
            )

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def display(self) -> None:
            print(self)

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height if self._validate(height, "Height") else 0.0
        self._age = age if self._validate(age, "Age") else 0
        self._stats = Plant._Stats()

    def __str__(self) -> str:
        return (
            f"{Ui.BOLD}{self._name}{Ui.RESET}: "
            f"{Ui.GREEN}{self._height}cm{Ui.RESET}, "
            f"{Ui.YELLOW}{self._age} days old{Ui.RESET}"
        )

    def show(self) -> None:
        self._stats.add_show()
        print(self)

    def grow(self, rate: float) -> bool:
        self._stats.add_grow()
        if self._validate(rate, "Height"):
            self._height = round(self._height + rate, 1)
            return True
        return False

    def age(self, days: int) -> bool:
        self._stats.add_age()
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

    def get_name(self) -> str:
        return self._name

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

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unnamed by Adam", 0, 0)

    def show_stats(self) -> None:
        self._stats.display()


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str = "Unknown",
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
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def __str__(self) -> str:
            return (
                f"{super().__str__()}\n{Ui.CYAN}{self._shade}{Ui.RESET} shade"
            )

        def add_shade(self) -> None:
            self._shade += 1

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float = 0.0
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = trunk_diameter
        self._stats: Tree._TreeStats = Tree._TreeStats()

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
        self._stats.add_shade()


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str = "Unknown",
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


def display_stats(plant: Plant) -> None:
    Ui().note(f"statistics for {plant.get_name()}")
    plant.show_stats()


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str = "Unknown",
        bloomed: bool = False,
    ) -> None:
        super().__init__(name, height, age, color, bloomed)
        self._seed = 42 if bloomed else 0

    def __str__(self) -> str:
        return (
            f"{super().__str__()}\n"
            f"{Ui.GREY}Seeds:{Ui.RESET} "
            f"{Ui.BOLD}{Ui.YELLOW}{self._seed}{Ui.RESET}"
        )

    def bloom(self) -> None:
        super().bloom()
        self._seed = 42


if __name__ == "__main__":
    ui = Ui()
    ui.header("Numbers")

    ui.section("Check year-old")
    for days in (30, 400):
        verdict = Plant.is_older_than_year(days)
        color = Ui.GREEN if verdict else Ui.RED
        print(
            f"Is {days} days more than a year? -> "
            f"{Ui.BOLD}{color}{verdict}{Ui.RESET}"
        )
    print()

    ui.section("Flower")
    rose = Flower("Rose of Sharon", 15, 10, "red")
    rose.show()
    display_stats(rose)
    ui.note("asking the rose to grow and bloom")
    rose.grow(8)
    rose.bloom()
    rose.show()
    display_stats(rose)
    print()

    ui.section("Tree")
    life = Tree("Tree of Life", 200, 353685, 5.0)
    life.show()
    display_stats(life)
    ui.note("asking the Tree of Life to produce shade")
    life.produce_shade()
    display_stats(life)
    print()

    ui.section("Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow")
    sunflower.show()
    ui.note("make sunflower grow, age and bloom")
    sunflower.grow(30)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)
    print()

    ui.section("Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    display_stats(unknown)
