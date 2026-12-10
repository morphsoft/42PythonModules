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


class DataStream:
    """Routes every element of a stream to a processor that accepts it."""

    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        """Add a processor to the list of possible destinations."""
        self._processors.append(proc)

    def _find_processor(self, element: Any) -> DataProcessor | None:
        """Return the first registered processor that accepts element."""
        for proc in self._processors:
            if proc.validate(element):
                return proc
        return None

    def process_stream(self, stream: list[Any]) -> None:
        """Send each element to the first processor that validates it."""
        for element in stream:
            proc = self._find_processor(element)
            if proc is None:
                print("DataStream error - "
                      f"Can't process element in stream: {element}")
                continue
            try:
                proc.ingest(element)
            except (TypeError, ValueError) as error:
                print(f"DataStream error - {proc.name}: {error}")

    def print_processors_stats(self) -> None:
        """Print how much each processor received and still holds."""
        print("== DataStream statistics ==")
        if len(self._processors) == 0:
            print("No processor found, no data")
            return
        for proc in self._processors:
            print(f"{proc.name}: total {proc.total_processed()} items "
                  f"processed, remaining {proc.remaining()} on processor")


def consume(proc: DataProcessor, count: int) -> None:
    """Take up to count items out of a processor."""
    for _ in range(count):
        if proc.remaining() == 0:
            return
        proc.output()


def main() -> None:
    """Run the data stream scenario."""
    print("=== Code Nexus - Data Stream ===")
    print()
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()
    print()

    print("Registering Numeric Processor")
    numeric = NumericProcessor()
    stream.register_processor(numeric)
    print()

    batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [{"log_level": "WARNING",
          "log_message": "Telnet access! Use ssh instead"},
         {"log_level": "INFO", "log_message": "User wil is connected"}],
        42,
        ["Hi", "five"],
    ]
    print(f"Send first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()
    print()

    print("Registering other data processors")
    text = TextProcessor()
    log = LogProcessor()
    stream.register_processor(text)
    stream.register_processor(log)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()
    print()

    print("Consume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    consume(numeric, 3)
    consume(text, 2)
    consume(log, 1)
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
