from pathlib import Path

def parse_line(data: str) -> dict[str,str] | None:
    data = data.strip().split(maxsplit=4)
    acceptable = ["INFO","WARNING","ERROR"]
    keys = ["date","time","level","user","message"]
    if(len(data) < 5 or data[2] not in acceptable or not data[3].startswith("user=")):
        return None
    data[3] = data[3].removeprefix("user=")
    if(not data[3]):
        return None
    result = dict(zip(keys,data))
    return result

if __name__ == "__main__":
    path = Path.cwd()/ "week_01/app.log"
    with open(path,'r',newline="",encoding="utf-8") as file:
        for line in file:
            print(parse_line(line))

