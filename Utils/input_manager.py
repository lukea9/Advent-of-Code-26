from pathlib import Path

def getInput(import_file, name):
    file_path = Path(import_file).parent / (name +".txt")
    with open(file_path) as file:
        f = file.readlines()
    #print(f)
    def filter_list(val):
        for index, value in enumerate(val):
            f[index] = value.strip()
    filter_list(f)
    return f