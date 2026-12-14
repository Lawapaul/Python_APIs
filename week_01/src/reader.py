from pathlib import Path


class LogFileError(Exception):
    pass

def read_lines(path):
    try:
        with open(path,'r',encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError as e:
        raise LogFileError(f"File not found at: {path}. Check again!") from e


if __name__ == "__main__":
    path = Path.cwd()/ "week_02/app.log"
    read_lines(path)