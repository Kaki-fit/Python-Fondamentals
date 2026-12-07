from typing import Any, Protocol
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


class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        pass          


class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        batch: list[str] = []
        for entry in data:
            batch.append(entry[1])
        csv: str = ",".join(batch)
        print(f"CSV Output:\n{csv}")


class JSONPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        batch: list[str] = []
        for entry in data:
            batch.append(f'"item_{entry[0]}": "{entry[1]}"')
        jsonp: str = ", ".join(batch)
        print(f"JSON Output:\n{{{jsonp}}}")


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for nen in self.process:
            batch: list[tuple[int, str]] = []
            for _ in range(nb):
                try:
                    batch.append(nen.output())
                except IndexError:
                    break
            if batch:
                plugin.process_output(batch)


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===\n")
    print("Initialize Data Stream...\n")
    stream = DataStream()
    stream.print_processors_stats()
    print("\nRegistering Processors")
    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()
    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(log)

    batch1: list[Any] = [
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
    print(f"\nSend first batch of data on stream: {batch1}")
    stream.process_stream(batch1)

    print()
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    csv_plugin = CSVPlugin()
    stream.output_pipeline(3, csv_plugin)

    print()
    stream.print_processors_stats()

    batch2: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR", "log_message": "500 server crash"},
            {"log_level": "NOTICE", "log_message":
             "Certificate expires in 10 days"},
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print(f"\nSend another batch of data: {batch2}")
    stream.process_stream(batch2)

    print()
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    json_plugin = JSONPlugin()
    stream.output_pipeline(5, json_plugin)

    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
