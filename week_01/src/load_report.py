from .models import Report
from .parser import parse_line
from pathlib import Path

import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def load_report(path: Path) -> Report:
    entries = []
    with open(path, 'r', newline="", encoding="utf-8") as file:
        skipped = 0
        for line in file:
            parsed = parse_line(line)
            if not parsed:
                skipped+=1
            if parsed:
                entries.append(parsed)

        if skipped:
            logger.info("Skipped %d lines. Be careful",skipped)
    return Report(entries=entries)

if __name__ == "__main__":
    report = load_report(Path.cwd() / "week_01/app.log")
    for level in ["INFO", "WARNING", "ERROR"]:
        print(level, ":", report.count(level))
