from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def combined(target: str, power: int) -> tuple[str, str]:
        return spell1(target, power), spell2(target, power)

    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def amped(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amped


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def cond(target: str, power: int) -> str:
        return (
            spell(target, power)
            if condition(target, power)
            else "Spell fizzled"
        )

    return cond


def spell_sequence(spells: list[Callable]) -> Callable:
    def seq(target: str, power: int) -> list[str]:
        return [s(target, power) for s in spells]

    return seq


def main() -> None:
    def fireball(target: str, power: int) -> str:
        return f"Fireball hits {target} for {power} damage"

    def heal(target: str, power: int) -> str:
        return f"Heal restores {target} for {power} HP"

    def strong_enough(target: str, power: int) -> bool:
        return power >= 20

    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    print(combined("Dragon", 10))

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    print(f"Original: {fireball('Dragon', 10)}")
    print(f"Amplified: {mega_fireball('Dragon', 10)}")

    print("\nTesting conditional caster (min 20)...")
    picky_fireball = conditional_caster(strong_enough, fireball)
    print(picky_fireball("Dragon", 20))
    print(picky_fireball("Dragon", 5))

    print("\nTesting spell sequence...")
    combo = spell_sequence([fireball, heal, mega_fireball])
    for result in combo("Dragon", 10):
        print(result)


if __name__ == "__main__":
    main()
