# Zeichnen eines Quadrats mit der Turtle
from turtle import Turtle

sophia = Turtle()

def main():
    sophia.hideturtle()
    draw_square()
    sophia.screen.mainloop()

# Sophia zeichnet ein Quadrat
def draw_square(size=100):
    for _ in range(4):
        sophia.forward(size)
        sophia.right(90)

main()
