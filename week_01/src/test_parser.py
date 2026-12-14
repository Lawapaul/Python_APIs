from week_01.src.parser import parse_line
from week_01.src.load_report import load_report
from week_01.src.reader import LogFileError,read_lines
import pytest

def test_valid_line():
    line = "2026-12-07 10:00:01 INFO user=asha Login ok"
    result = parse_line(line)
    assert result is not None
    assert result.level in ["INFO","WARNING","ERROR"]

def test_broken_line():
    line = "broken line"
    result = parse_line(line)
    assert result is None

def test_unknown_level():
    line = "2026-12-07 10:00:01 DEBUG user=asha Login ok"
    result = parse_line(line)
    assert result is None

def test_empty_line():
    line = ""
    result = parse_line(line) 
    assert result is None

def test_impossible_date():
    line = "2026-13-07 10:00:01 INFO user=asha Login ok"
    result = parse_line(line)
    assert result is None


def test_empty_file(tmp_path):
    path = tmp_path / "test.log"
    path.write_text("")
    result = load_report(path)
    assert len(result.entries) == 0

def test_missing_file():
    with pytest.raises(LogFileError):
        read_lines("")




    