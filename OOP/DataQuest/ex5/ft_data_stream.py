import random as rn
import typing as tp

PLAYERS: list[str] = ["nova", "orion", "vega", "lyra", "atlas", "sirius"]

ACTIONS: list[str] = [
    "warp",
    "dock",
    "scan",
    "mine",
    "launch",
    "orbit",
    "jettison",
    "refuel",
    "spacewalk",
]


def gen_event() -> tp.Generator[tuple[str, str], None, None]:
    while True:
        yield (rn.choice(PLAYERS), rn.choice(ACTIONS))


def consume_event(
    events: list[tuple[str, str]],
) -> tp.Generator[tuple[str, str], None, None]:
    while len(events) > 0:
        idx = rn.randint(0, len(events) - 1)
        item = events[idx]
        del events[idx]
        yield item


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")

    gen = gen_event()
    events: list[tuple[str, str]] = []

    for i in range(1000):
        name, action = next(gen)
        print(f"Event {i}: Player {name} did action {action}")

    for _ in range(10):
        events = events + [next(gen)]

    print(f"Built list of 10 events: {events}")

    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")
