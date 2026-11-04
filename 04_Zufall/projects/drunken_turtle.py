from turtle import Turtle
import random

STEP_SIZE = 10


def main():
    random.seed()
    sophia = Turtle()
    sophia.stagger(200)
    sophia.screen.mainloop()


def move_drunken(turtle, distance):
    moved = 0
    while moved < distance - STEP_SIZE:
        turtle.forward(STEP_SIZE)
        angle = random.randint(0, 360)
        turtle.right(angle)
        moved += STEP_SIZE
    turtle.forward(distance - moved)


Turtle.stagger = move_drunken

main()
