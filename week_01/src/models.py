from dataclasses import dataclass, field
from datetime import datetime


@dataclass
class LogEntry:
    date_time: datetime
    level: str
    user: str
    message: str


@dataclass
class Report:
    entries: list[LogEntry] = field(default_factory=list)

    def count(self, level: str) -> int:
        return sum(1 for entry in self.entries if entry.level == level)

    def since(self, start: datetime) -> "Report":
        return Report(entries=[e for e in self.entries if e.date_time >= start])

    def users(self) -> set[str]:
        return set(e.user for e in self.entries)
