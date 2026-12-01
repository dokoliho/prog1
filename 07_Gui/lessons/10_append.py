with open("highscore.txt", "a") as f:
    f.write("Anna;1200\n")

with open("highscore.txt", "a") as f:
    f.write("Ben;950\n")

with open("highscore.txt", "r") as f:
    print(f.read())
