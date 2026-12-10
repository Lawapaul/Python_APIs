from .count import count_levels
from pathlib import Path

def most_common(path: Path):
    valid,invalid = count_levels(path)
    sorted_valid = dict(sorted(valid.items(), key = lambda item: item[1],reverse=True))
    return sorted_valid

if __name__ == "__main__":
    path = Path.cwd() / "week_01/app.log"
    res = most_common(path)
    for key,value in res.items():
            print(key," : ",value)