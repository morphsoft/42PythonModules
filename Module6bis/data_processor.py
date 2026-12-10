from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    """Common interface shared by every data processor."""

    def __init__(self, name: str) -> None:
        self.name = name
        self._items: list[tuple[int, str]] = []
        self._rank = 0

    def _store(self, item: str) -> None:
        """Keep one item, tagged with its processing rank."""
        self._items.append((self._rank, item))
        self._rank += 1

    def total_processed(self) -> int:
        """Number of items ingested since the processor was created."""
        return self._rank

    def remaining(self) -> int:
        """Number of items still waiting to be extracted."""
        return len(self._items)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Tell whether this processor can ingest the given data."""

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Process the data and store it piece by piece."""

    def output(self) -> tuple[int, str]:
        """Remove and return the oldest item along with its rank."""
        if len(self._items) == 0:
            raise IndexError(f"{self.name} has no data left")
        return self._items.pop(0)


def is_number(value: Any) -> bool:
    """True for int and float values (bool does not count)."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def is_log(value: Any) -> bool:
    """True for a non-empty dict whose keys and values are all strings."""
    if not isinstance(value, dict) or len(value) == 0:
        return False
    for key, item in value.items():
        if not isinstance(key, str) or not isinstance(item, str):
            return False
    return True


class NumericProcessor(DataProcessor):
    """Processes ints, floats and lists of them."""

    def __init__(self) -> None:
        super().__init__("Numeric Processor")

    def validate(self, data: Any) -> bool:
        if is_number(data):
            return True
        if isinstance(data, list) and len(data) > 0:
            return all(is_number(item) for item in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise TypeError("Improper numeric data")
        if isinstance(data, list):
            for number in data:
                self._store(str(number))
        else:
            self._store(str(data))


class TextProcessor(DataProcessor):
    """Processes strings and lists of strings."""

    def __init__(self) -> None:
        super().__init__("Text Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list) and len(data) > 0:
            return all(isinstance(item, str) for item in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise TypeError("Improper text data")
        if isinstance(data, list):
            for text in data:
                self._store(text)
        else:
            self._store(data)


class LogProcessor(DataProcessor):
    """Processes dicts of strings (log entries) and lists of them."""

    def __init__(self) -> None:
        super().__init__("Log Processor")

    def validate(self, data: Any) -> bool:
        if is_log(data):
            return True
        if isinstance(data, list) and len(data) > 0:
            return all(is_log(item) for item in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise TypeError("Improper log data")
        if isinstance(data, list):
            for entry in data:
                self._store(": ".join(entry.values()))
        else:
            self._store(": ".join(data.values()))


def extract(processor: DataProcessor, count: int, label: str) -> None:
    """Take count items out of the processor and print them."""
    plural = "s" if count > 1 else ""
    print(f" Extracting {count} value{plural}...")
    for _ in range(count):
        if processor.remaining() == 0:
            print(" Nothing left to extract")
            return
        rank, value = processor.output()
        print(f" {label} {rank}: {value}")


def main() -> None:
    """Test each processor with valid and invalid data."""
    print("=== Code Nexus - Data Processor ===")
    print()

    print("Testing Numeric Processor...")
    numeric = NumericProcessor()
    print(f" Trying to validate input '42': {numeric.validate(42)}")
    print(f" Trying to validate input 'Hello': {numeric.validate('Hello')}")
    print(" Test invalid ingestion of string 'foo' without prior validation:")
    try:
        numeric.ingest("foo")
    except TypeError as error:
        print(f" Got exception: {error}")
    numbers: list[int | float] = [1, 2, 3, 4, 5]
    print(f" Processing data: {numbers}")
    numeric.ingest(numbers)
    extract(numeric, 3, "Numeric value")
    print()

    print("Testing Text Processor...")
    text = TextProcessor()
    print(f" Trying to validate input '42': {text.validate(42)}")
    words = ["Hello", "Nexus", "World"]
    print(f" Processing data: {words}")
    text.ingest(words)
    extract(text, 1, "Text value")
    print()

    print("Testing Log Processor...")
    log = LogProcessor()
    print(f" Trying to validate input 'Hello': {log.validate('Hello')}")
    entries = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f" Processing data: {entries}")
    log.ingest(entries)
    extract(log, 2, "Log entry")


if __name__ == "__main__":
    main()
