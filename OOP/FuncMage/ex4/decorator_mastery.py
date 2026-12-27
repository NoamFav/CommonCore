import time
from collections.abc import Callable
from functools import wraps
from typing import Any


def spell_timer(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Casting {func.__name__}...")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"Spell completed in {time.perf_counter() - start:.3f} seconds")
        return result

    return wrapper


def power_validator(min_power: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            power = kwargs["power"] if "power" in kwargs else args[-1]
            if power < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)

        return wrapper

    return decorator


def retry_spell(max_attempts: int) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for n in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    print(
                        "Spell failed, "
                        f"retrying... (attempt {n}/{max_attempts})"
                    ) if n < max_attempts else None
            return f"Spell casting failed after {max_attempts} attempts"

        return wrapper

    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and all(c.isalpha() or c == " " for c in name)

    @power_validator(10)
    def cast_spell(self, spell_name: str, power: int) -> str:
        return f"Successfully cast {spell_name} with {power} power"


def main() -> None:
    @spell_timer
    def fireball() -> str:
        time.sleep(0.1)
        return "Fireball cast!"

    @power_validator(10)
    def lightning(target: str, power: int) -> str:
        return f"Lightning hits {target} for {power} damage"

    @retry_spell(3)
    def cursed_spell() -> str:
        raise RuntimeError("The spell backfired")

    @retry_spell(3)
    def war_cry() -> str:
        return "Waaaaaaagh spelled !"

    print("Testing spell timer...")
    print(f"Result: {fireball()}")
    print(f"Name preserved: {fireball.__name__}")

    print("\nTesting power validator...")
    print(lightning("Dragon", 15))
    print(lightning("Dragon", power=5))

    print("\nTesting retrying spell...")
    print(cursed_spell())
    print(war_cry())

    print("\nTesting MageGuild...")
    print(MageGuild.validate_mage_name("Alex Storm"))
    print(MageGuild.validate_mage_name("R2D2"))
    guild = MageGuild()
    print(guild.cast_spell("Lightning", 15))
    print(guild.cast_spell("Lightning", 5))


if __name__ == "__main__":
    main()
