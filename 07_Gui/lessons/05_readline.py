def do_something_with_line(line):
    print(line, end="")

with open("Datei.txt", "r") as f:
    line = f.readline()
    while len(line) > 0:
        do_something_with_line(line)
        line = f.readline()

