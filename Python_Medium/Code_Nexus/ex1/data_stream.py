from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.data: list[tuple[int, str]] = []
        self.cont: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.data:
            raise IndexError("No data available")
        return self.data.pop(0)

    def _store(self, value: str) -> None:
        self.data.append((self.cont, value))
        self.cont += 1


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if type(data) in (int, float):
            return True
        elif type(data) is list:
            return all(type(x) in (int, float) for x in data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        if type(data) is list:
            for value in data:
                self._store(str(value))
        else:
            self._store(str(data))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if type(data) is str:
            return True
        elif type(data) is list:
            return all(type(x) is str for x in data)
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")
        if type(data) is list:
            for value in data:
                self._store(value)
        else:
            self._store(str(data))


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if type(data) is dict:
            return all(
                type(k) is str and type(v) is str for k, v in data.items()
            )
        elif type(data) is list:
            return all(self.validate(item) for item in data)
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            for entry in data:
                self._store(self._format_entry(entry))
        else:
            self._store(self._format_entry(data))

    def _format_entry(self, entry: dict[str, str]) -> str:
        level = entry.get("log_level", "")
        message = entry.get("log_message", "")
        return f"{level}: {message}"


class DataStream():
    def __init__(self) -> None:
        self.process: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.process.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            trouve = False
            for proc in self.process:
                if proc.validate(element):
                    proc.ingest(element)
                    trouve = True
                    break
            if not trouve:
                print(f"DataStream error - "
                      f"Can't process element in stream: {element}")

    def print_processors_stats(self) -> None:
        if len(self.process) == 0:
            print("No processor found, no data")
        else:
            for proc in self.process:
                print(f"{type(proc).__name__}: "
                      f"total {proc.cont} "
                      f"items processed, remaining "
                      f"{len(proc.data)} on processor")


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")
    stream = DataStream()
    print("Initialize Data Stream...")
    print("== DataStream statistics ==")
    stream.print_processors_stats()
    print("\nRegistering Numeric Processor\n")
    stream.register_processor(NumericProcessor())
    log_batch = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING", "log_message":
             "Telnet access! Use ssh instead"},
            {"log_level": "INFO", "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],

    ]
    print("Send first batch of data on stream: ", log_batch)
    stream.process_stream(log_batch)
    print("== DataStream stastistics ==")
    stream.print_processors_stats()
    print("")

    print("Registering other data processors")
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())
    print("Send the same batch again")
    print("== DataStream stastistics ==")
    stream.process_stream(log_batch)
    stream.print_processors_stats()
    print("")

    print("Consume some elements from the data "
          "processors: Numeric 3, Text 2, Log 1")
    print("== DataStream statistics ==")
    numeric, text, log = stream.process
    for _ in range(3):
        numeric.output()
    for _ in range(2):
        text.output()
    log.output()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
