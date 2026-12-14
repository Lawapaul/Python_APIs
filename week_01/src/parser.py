from pathlib import Path
from .models import LogEntry
from datetime import datetime

def parse_line(data: str) -> LogEntry | None:
    data = data.strip().split(maxsplit=4)
    acceptable = ["INFO","WARNING","ERROR"]
    keys = ["date","time","level","user","message"]
    if(len(data) < 5 or data[2] not in acceptable or not data[3].startswith("user=")):
        return None
    data[3] = data[3].removeprefix("user=")
    if(not data[3]):
        return None
    result = dict(zip(keys,data))
    date_format = '%Y-%m-%d %H:%M:%S'
    try:
        date_time = datetime.strptime(result['date'] + " " + result['time'],date_format)
        month = date_time.month
        if month > 12 or month < 0:
            return None
    except ValueError:
        return None
    obj = LogEntry(date_time,result['level'],result['user'],result['message'])
    return obj

if __name__ == "__main__":
    path = Path.cwd()/ "week_01/app.log"
    entries = []
    with open(path,'r',newline="",encoding="utf-8") as file:
        for line in file:
            curr = parse_line(line)
            if curr is not None:
                entries.append(curr)
    print(entries)

