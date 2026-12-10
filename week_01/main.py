from .src import count,most_common
from pathlib import Path

def main(path):
    valid,invalid = count.count_levels(path)
    sorted_valid = most_common.most_common(path)

    print("Counter:")
    for key,value in valid.items():
        print(key,":",value)

    print("\nSorted:")
    for key,value in sorted_valid.items():
        print(key,":",value)

    print("\nInvalid:")
    for item in invalid:
        print(item)

if __name__ == "__main__":
    path = Path.cwd()/ "week_01/app.log"
    main(path)