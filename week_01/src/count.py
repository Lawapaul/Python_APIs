from pathlib import Path

def count_levels(path: Path) -> tuple[dict[str,int],list[dict[int,str]]]:
    valid = {}
    invalid = []
    counter = 0
    try:
        with open(path,'r',newline="",encoding="utf-8") as file:
            data = file.readlines()
            for line in data:
                curr = line.strip().split(" ")
                if(len(curr) < 5):
                    invalid.append(line)
                else:
                    valid[curr[2]] = valid.get(curr[2],0)+1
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

