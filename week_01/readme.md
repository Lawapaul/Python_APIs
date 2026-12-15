# Introduction

So week 01 is used to understand basic python concepts which included imports, modules, file handling, error handling, dataclasses, hints , logger and pytest. These features helps to build a modular project at industry level.

# Overview

This project reads a log file and counts how many lines there are at each level 
(INFO, WARNING, ERROR). Each valid line is parsed into a `LogEntry` object 
(date, time, level, user, message), and a `Report` object holds the full list 
of entries, with methods to count by level and filter by time.

- `reader.py` — loads the log file and reports errors clearly if it's missing
- `parser.py` — turns one raw log line into a LogEntry (or None if invalid)
- `models.py` — the LogEntry and Report dataclasses
- `count.py` — the command-line entry point: loads, parses, and prints counts
- `test_parser.py` — pytest tests for the parser

# Setup

git clone https://github.com/YOURNAME/ai-journey.git
cd ai-journey
python -m venv .venv
source .venv/bin/activate      
# Windows: .venv\Scripts\activate
pip install pytest


# Run
Run: python week01/count.py week01/app.log


# Example output:

INFO: 2
WARNING: 1
ERROR: 1

# Filter by level:

python week01/count.py week01/app.log --level ERROR

# Test
python -m pytest week01 -v