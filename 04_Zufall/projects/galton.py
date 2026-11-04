import pygame
import random

# Festlegung der Konstanten
WIDTH = 200
HEIGHT = 320
SIZE = (WIDTH, HEIGHT)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)
FPS = 40
ACCELERATION = 1
NAIL_RADIUS = 5
BALL_RADIUS = 3
SLOT_COUNT = 4
SLOT_HEIGHT = 120
SLOT_WIDTH = 50

# Hauptfunktion mit Standardstruktur eines Pygame
def main():
    random.seed()
    screen = init_game()
    game_loop(screen)
    exit_game()


# Initialisierung von Pygame
def init_game():
    global nails, slot_counts, ball, clock
    nails = [(100, 50), (75, 100), (125, 100), (50, 150), (100, 150), (150, 150)]
    slot_counts = [0] * SLOT_COUNT
    ball = (WIDTH // 2, 0, 0, 0)
    pygame.init()
    clock = pygame.time.Clock()
    return pygame.display.set_mode(SIZE)


# Game-Loop
def game_loop(screen):
    while True:
        if event_handling() == False:
            break
        if update_game() == False:
            break
        draw_game(screen)
        clock.tick(FPS)

# Beenden von Pygame
def exit_game():
    pygame.quit()


# Event-Behandlung
def event_handling():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True


# Aktualisierung des Spiels
def update_game():
    global ball
    ball = (ball[0] + ball[2], ball[1] + ball[3], ball[2], ball[3] + ACCELERATION)
    bounce_off_nails()
    count_ball_in_slot()
    return True


def bounce_off_nails():
    global ball
    for nail in nails:
        if is_circle_collision(nail[0], nail[1], NAIL_RADIUS, ball[0], ball[1], BALL_RADIUS):
            x_speed = random.choice([-2, 2])
            ball = (ball[0] + NAIL_RADIUS * x_speed // 2, ball[1], x_speed, 0)


def count_ball_in_slot():
    global ball
    if ball[1] >= HEIGHT - SLOT_HEIGHT:
        slot = ball[0] // SLOT_WIDTH
        slot_counts[slot] += 1
        ball = (WIDTH // 2, 0, 0, 0)


def is_circle_collision(x1, y1, radius1, x2, y2, radius2):
    return (x1 - x2) ** 2 + (y1 - y2) ** 2 <= (radius1 + radius2) ** 2


# Zeichnen des Spiels
def draw_game(screen):
    screen.fill(BLACK)
    for nail in nails:
        pygame.draw.circle(screen, WHITE, nail, NAIL_RADIUS)
    pygame.draw.circle(screen, RED, (ball[0], ball[1]), BALL_RADIUS)
    for i in range(SLOT_COUNT):
        pygame.draw.rect(screen, RED, (i * SLOT_WIDTH + 1, HEIGHT - slot_counts[i], SLOT_WIDTH - 2, slot_counts[i]))
    for i in range(1, SLOT_COUNT):
        pygame.draw.rect(screen, WHITE, (i * SLOT_WIDTH, HEIGHT - SLOT_HEIGHT, 1, SLOT_HEIGHT))
    pygame.display.flip()


# Start des Programms
main()