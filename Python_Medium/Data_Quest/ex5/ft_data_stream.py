import typing
import random

name: list[str] = ["bob", "alice", "charlie", "dylan"]

action: list[str] = ["sleep", "eat", "climd", "grab", "move",
                     "swim", "run", "release"]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        x = random.choice(name)
        y = random.choice(action)
        yield (x, y)


def consume_event(events: list):
    while events:
        element = random.choice(events)
        events.remove(element)
        yield element


def main() -> None:
    print("Game Data Stream Processor ===")
    event = gen_event()
    for i in range(1000):
        x, y = next(event)
        print(f"Event {i}: Player {x} did action {y}")

    buile = []
    for _ in range(10):
        buile.append(next(event))
    print("Built list of 10 events: ", buile)

    for evt in consume_event(buile,):
        print("Got event from list: ", evt)
        print("Remains in list: ", buile)


if __name__ == "__main__":
    main()
