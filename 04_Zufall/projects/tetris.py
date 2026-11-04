import pygame
import random

# Festlegung der Konstanten
SPEED = 4
FPS = 25
WHITE = (255, 255, 255)
BLOCK_SIZE = 7 * SPEED
WIDTH = 14 * BLOCK_SIZE
HEIGHT = WIDTH
SIZE = (WIDTH, HEIGHT)

BLOCK1 = (BLOCK_SIZE, BLOCK_SIZE) # Einer-Block
BLOCK2 = (2 * BLOCK_SIZE, BLOCK_SIZE) # horizontaler Zweier-Block
BLOCK3 = (BLOCK_SIZE, 2 * BLOCK_SIZE) # vertikaler Zweier-Block
BLOCK4 = (2 * BLOCK_SIZE, 2 * BLOCK_SIZE) # Vierer-Block
BLOCK_SIZES = [BLOCK1, BLOCK2, BLOCK3, BLOCK4]


# Hauptfunktion mit Standardstruktur eines Pygame
def main():
    screen = init_game()
    game_loop(screen)
    exit_game()


# Initialisierung von Pygame
def init_game():
    global retired_blocks
    global active_block
    global clock
    random.seed()
    retired_blocks = [] # Liste der Blöcke, die nicht mehr fallen
    active_block = create_block() # Der fallende Block
    clock = pygame.time.Clock()
    pygame.init()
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
    retire_block_at_bottom()
    if active_block is None:
        return False
    retire_block_on_hit()
    if active_block is None:
        return False
    move_active_block()
    return True


def retire_block_at_bottom():
    global active_block, retired_blocks
    size = active_block[0]
    if active_block[2] + size[1] >= HEIGHT:
        retired_blocks.append(active_block)
        active_block = create_block()


def retire_block_on_hit():
    global active_block, retired_blocks
    if is_blocked(active_block):
        retired_blocks.append(active_block)
        active_block = create_block()


def is_blocked(block):
    block_size = block[0]
    for retired_block in retired_blocks:
        retired_block_size = retired_block[0]
        if is_block_hit_from_top(block[1], block[2], block_size,
                                 retired_block[1], retired_block[2], retired_block_size):
            return True
    return False


def is_block_hit_from_top(x1, y1, size1, x2, y2, size2):
    if x1 >= x2 + size2[0] or x2 >= x1 + size1[0]:
        return False
    if y1 + size1[1] < y2:
        return False
    return True


def move_active_block():
    global active_block
    size = active_block[0]
    # Fallen
    active_block = (size, active_block[1], active_block[2] + SPEED, active_block[3])
    # Seitwärts bewegen
    move_left_if_pressed()
    move_right_if_pressed()


def move_left_if_pressed():
    global active_block
    size = active_block[0]
    keys_pressed = pygame.key.get_pressed()
    if keys_pressed[pygame.K_LEFT] and active_block[1] >= BLOCK_SIZE:
        for retired_block in retired_blocks:
            if would_move_into_block(active_block, retired_block, -BLOCK_SIZE):
                break
        else:
            active_block = (size, active_block[1] - BLOCK_SIZE, active_block[2], active_block[3])


def move_right_if_pressed():
    global active_block
    size = active_block[0]
    keys_pressed = pygame.key.get_pressed()
    if keys_pressed[pygame.K_RIGHT] and active_block[1] + size[0] <= WIDTH - BLOCK_SIZE:
        for retired_block in retired_blocks:
            if would_move_into_block(active_block, retired_block, +BLOCK_SIZE):
                break
        else:
            active_block = (size, active_block[1] + BLOCK_SIZE, active_block[2], active_block[3])


def would_move_into_block(block, other_block, dx):
    size = block[0]
    other_size = other_block[0]
    if block[1] + dx >= other_block[1] + other_size[0] or other_block[1] >= block[1] + size[0] + dx:
        return False
    if block[2] + size[1] < other_block[2]:
        return False
    return True

def create_block():
    block = (random.choice(BLOCK_SIZES), WIDTH // 2, 0,
            (random.randint(0, 254), random.randint(0, 254), random.randint(0, 254)))
    if is_blocked(block):
        return None
    return block

# Zeichnen des Spiels
def draw_game(screen):
    screen.fill(WHITE)
    draw_block(screen, active_block)
    for block in retired_blocks:
        draw_block(screen, block)
    pygame.display.flip()

def draw_block(screen, block):
    size = block[0]
    color = block[3]
    pygame.draw.rect(screen, color, (block[1], block[2], size[0], size[1]))

# Start des Programms
main()
