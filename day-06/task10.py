# Day 6 - Task 10: Read File Safely

def read_file_safely(filename):

    try:
        with open(filename, "r", encoding="utf-8") as file:
            return file.read()

    except FileNotFoundError:
        return "File not found"


print(read_file_safely("sample.txt"))