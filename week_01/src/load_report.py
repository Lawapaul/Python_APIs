from .models import Report
from .parser import parse_line
from pathlib import Path

def load_report(path: Path) -> Report:
    entries = []
    with open(path, 'r', newline="", encoding="utf-8") as file:
        for line in file:
            parsed = parse_line(line)
            if parsed:
                entries.append(parsed)
    return Report(entries=entries)

if __name__ == "__main__":
    report = load_report(Path.cwd() / "week_01/app.log")
    for level in ["INFO", "WARNING", "ERROR"]:
        print(level, ":", report.count(level))
