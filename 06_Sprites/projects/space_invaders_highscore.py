from space_invaders import SpaceInvaders, SIZE

FILENAME = "highscore.txt"


def save_score(name, score):
    with open(FILENAME, "a", encoding="utf-8") as f:
        f.write(f"{name};{score}\n")


def read_scores():
    scores = []
    with open(FILENAME, "r", encoding="utf-8") as f:
        for line in f:
            parts = line.strip().split(";")
            if len(parts) == 2:
                scores.append((int(parts[1]), parts[0]))
    scores.sort(reverse=True)
    return scores


def print_top_scores(scores, count):
    print("Highscores:")
    for score, name in scores[:count]:
        print(f"{score:6}  {name}")


if __name__ == "__main__":
    game = SpaceInvaders("Space Invaders", size=SIZE)
    game.run()
    print(f"Sie haben {game.score} Punkte erreicht.")
    name = input("Ihr Name: ")
    save_score(name, game.score)
    print_top_scores(read_scores(), 5)
