import pygame
import random
from particle import Particle

# Festlegung der Konstanten
WIDTH = 640
HEIGHT = 400
SIZE = (WIDTH, HEIGHT)
FPS = 40
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FONT_SIZE = 30
FONT_NAME = None   # None = default font
PAD_SIZE = (10, 50)
PAD_MARGIN = 10
PAD_SPEED = 3
BALL_RADIUS = 10
MIN_BALL_SPEED = 3
MAX_BALL_SPEED = 5
DIRECTIONS = [-1, 1]
LEFT_KEY_UP = pygame.K_w
LEFT_KEY_DOWN = pygame.K_s
RIGHT_KEY_UP = pygame.K_UP
RIGHT_KEY_DOWN = pygame.K_DOWN


# Hauptfunktion mit Standardstruktur eines Pygame
def main():
    screen = init_game()
    game_loop(screen)
    exit_game()


# Initialisierung von Pygame
def init_game():
    global left_pad, right_pad, ball, clock, left_score, right_score, font
    pygame.init()
    pygame.display.set_caption("Pong")
    screen = pygame.display.set_mode(SIZE)
    left_pad = new_pad(PAD_MARGIN + PAD_SIZE[0] // 2)
    right_pad = new_pad(WIDTH - PAD_MARGIN - PAD_SIZE[0] // 2)
    ball = new_ball()
    left_score = 0
    right_score = 0
    font = pygame.font.Font(FONT_NAME, FONT_SIZE)
    clock = pygame.time.Clock()
    return screen


# Ein Schläger ist ein Partikel mit rechteckiger Grafik
def new_pad(x):
    pad = Particle(x, HEIGHT // 2)
    surface = pygame.Surface(PAD_SIZE)
    surface.fill(WHITE)
    pad.set_surface(surface.convert_alpha())
    return pad


# Der Ball ist ein Partikel mit runder Grafik und zufälliger Startgeschwindigkeit
def new_ball():
    ball = Particle(WIDTH // 2, HEIGHT // 2)
    surface = pygame.Surface((2 * BALL_RADIUS, 2 * BALL_RADIUS))
    surface.fill(BLACK)
    surface.set_colorkey(BLACK)
    pygame.draw.circle(surface, WHITE, (BALL_RADIUS, BALL_RADIUS), BALL_RADIUS)
    ball.set_surface(surface.convert_alpha())
    ball.velocity = (random.randint(MIN_BALL_SPEED, MAX_BALL_SPEED) * random.choice(DIRECTIONS),
                     random.randint(MIN_BALL_SPEED, MAX_BALL_SPEED) * random.choice(DIRECTIONS))
    return ball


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
    update_pads()
    update_ball()
    return True


def update_pads():
    keys_pressed = pygame.key.get_pressed()
    update_pad(left_pad, keys_pressed[LEFT_KEY_UP], keys_pressed[LEFT_KEY_DOWN])
    update_pad(right_pad, keys_pressed[RIGHT_KEY_UP], keys_pressed[RIGHT_KEY_DOWN])


# Die Geschwindigkeit des Schlägers hängt von den gedrückten Tasten ab
def update_pad(pad, key_up, key_down):
    speed = 0
    if key_up:
        speed -= PAD_SPEED
    if key_down:
        speed += PAD_SPEED
    pad.velocity = (0, speed)
    pad.update()
    y = max(PAD_SIZE[1] // 2, min(HEIGHT - PAD_SIZE[1] // 2, pad.position[1]))
    pad.position = (pad.position[0], y)


def update_ball():
    global ball, left_score, right_score
    ball.update()
    bounce_at_walls()
    bounce_at_pads()
    if ball.position[0] < 0:
        right_score += 1
        ball = new_ball()
    if ball.position[0] > WIDTH:
        left_score += 1
        ball = new_ball()


# Oben und unten prallt der Ball ab, sofern er sich auf die Wand zubewegt
def bounce_at_walls():
    vx, vy = ball.velocity
    if ball.position[1] - BALL_RADIUS <= 0 and vy < 0:
        ball.velocity = (vx, -vy)
    if ball.position[1] + BALL_RADIUS >= HEIGHT and vy > 0:
        ball.velocity = (vx, -vy)


# Am Schläger prallt der Ball nur ab, wenn er sich auf den Schläger zubewegt.
# Sonst würde er bei Überlappung in jedem Durchlauf erneut umkehren und "kleben".
def bounce_at_pads():
    vx, vy = ball.velocity
    ball_rect = rect_of(ball, (2 * BALL_RADIUS, 2 * BALL_RADIUS))
    if vx < 0 and ball_rect.colliderect(rect_of(left_pad, PAD_SIZE)):
        ball.velocity = (-vx, vy)
    if vx > 0 and ball_rect.colliderect(rect_of(right_pad, PAD_SIZE)):
        ball.velocity = (-vx, vy)


# Rechteck um die Position eines Partikels (Größe aus den Konstanten,
# damit wir nicht von außen auf die interne Variable _surface zugreifen)
def rect_of(particle, size):
    rect = pygame.Rect((0, 0), size)
    rect.center = particle.position
    return rect


# Zeichnen des Spiels
def draw_game(screen):
    screen.fill(BLACK)
    left_pad.draw(screen)
    right_pad.draw(screen)
    ball.draw(screen)
    draw_score(screen)
    pygame.display.flip()


def draw_score(screen):
    text = font.render(f"{left_score:02}  : {right_score:02}", True, WHITE)
    screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 10))


# Start des Programms
if __name__ == '__main__':
    main()
