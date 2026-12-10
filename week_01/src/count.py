from pathlib import Path
from parser import parse_line

def count_levels(path: Path) -> tuple[dict[str,int],list[dict[int,str]]]:
    valid = {}
    invalid = []
    counter = 0
    try:
        with open(path,'r',newline="",encoding="utf-8") as file:
            for line in file:
                data = parse_line(line)
                if(data==None):
                    invalid.append(line)
                else:
                    valid[data["level"]] = valid.get(data["level"],0)+1
    except FileNotFoundError:
        raise "File not found. Check again"

    return tuple((valid,invalid))


if __name__ == "__main__":
    path = Path.cwd()/ "week_01/app.log"
    valid,invalid = count_levels(path)
    print("Counter:")
    for key,value in valid.items():
        print(key," : ",value)

    print("\nInvalid: ")
    for iv in invalid:
        print(iv)

