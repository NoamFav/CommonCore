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


def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    num = NumericProcessor()
    print(f"Trying to validate input '42': {num.validate(42)}")
    print(f"Trying to validate input 'Hello': {num.validate('Hello')}")
    print("Test invalid ingestion of string 'foo' without prior validation:")
    try:
        num.ingest("foo")  # pyright: ignore[reportArgumentType]
    except ValueError as e:
        print(f"Got exception: {e}")
    nums: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data: {nums}")
    num.ingest(nums)
    print("Extracting 3 values...")
    for _ in range(3):
        rank, value = num.output()
        print(f"Numeric value {rank}: {value}")

    print("\nTesting Text Processor...")
    txt = TextProcessor()
    print(f"Trying to validate input '42': {txt.validate(42)}")
    texts = ["Hello", "Nexus", "World"]
    print(f"Processing data: {texts}")
    txt.ingest(texts)
    print("Extracting 1 value...")
    rank, value = txt.output()
    print(f"Text value {rank}: {value}")

    print("\nTesting Log Processor...")
    log = LogProcessor()
    print(f"Trying to validate input 'Hello': {log.validate('Hello')}")
    logs: list[dict[str, str]] = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f"Processing data: {logs}")
    log.ingest(logs)
    print("Extracting 2 values...")
    for _ in range(2):
        rank, value = log.output()
        print(f"Log entry {rank}: {value}")


if __name__ == "__main__":
    main()
