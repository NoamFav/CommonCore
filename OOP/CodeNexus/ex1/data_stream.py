import abc
from typing import Any, Callable  # noqa: UP035


class DataProcessor(abc.ABC):
    def __init__(self) -> None:
        self._data: list[tuple[int, str]] = []
        self._count: int = 0

    def _check(self, data: Any, item_ok: Callable[[Any], bool]) -> bool:
        if isinstance(data, list):
            return len(data) > 0 and all(item_ok(x) for x in data)
        return item_ok(data)

    @abc.abstractmethod
    def validate(self, data: Any) -> bool: ...

    @abc.abstractmethod
    def ingest(self, data: Any) -> None: ...

    def output(self) -> tuple[int, str]:
        return self._data.pop(0)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return self._check(
            data,
            lambda x: isinstance(x, (int, float)) and not isinstance(x, bool),
        )

    def ingest(self, data: float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if not isinstance(data, list):
            data = [data]
        for x in data:
            string_version = str(x)
            self._data.append((self._count, string_version))
            self._count += 1


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return self._check(data, lambda x: isinstance(x, str))

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper string data")
        if not isinstance(data, list):
            data = [data]
        for x in data:
            self._data.append((self._count, x))
            self._count += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return self._check(
            data,
            lambda x: (
                isinstance(x, dict)
                and all(
                    isinstance(k, str) and isinstance(v, str)
                    for k, v in x.items()
                )
                and "log_level" in x
                and "log_message" in x
            ),
        )

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if not isinstance(data, list):
            data = [data]
        for x in data:
            string_version = f"{x['log_level']}: {x['log_message']}"
            self._data.append((self._count, string_version))
            self._count += 1


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            for proc in self._processors:
                if proc.validate(element):
                    proc.ingest(element)
                    break
            else:
                print(
                    f"DataStream error -"
                    f" Can't process element in stream: {element}"
                )

    def print_processors_stats(self) -> None:
        print("=== DataStream statistics ===")
        if not self._processors:
            print("No processor found, no data")
        else:
            for proc in self._processors:
                print(
                    f"{proc.__class__.__name__}: "
                    f"total {proc._count} items processed, "
                    f"remaining {len(proc._data)} on processor"
                )


def main() -> None:
    print("=== Code Nexus - Data Stream ===")
    print("\nInitialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    num = NumericProcessor()
    txt = TextProcessor()
    log = LogProcessor()

    print("\nRegistering Numeric Processor")
    stream.register_processor(num)

    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    print(f"\nSend first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    stream.register_processor(txt)
    stream.register_processor(log)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print(
        "\nConsume some elements from the data processors: "
        "Numeric 3, Text 2, Log 1"
    )
    for _ in range(3):
        num.output()
    for _ in range(2):
        txt.output()
    log.output()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
