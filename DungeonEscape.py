
import pygame
import random

pygame.init()

# Game settings
CELL = 40
COLS = 21
ROWS = 15

WIDTH = COLS * CELL
HEIGHT = ROWS * CELL

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dungeon Escape")

clock = pygame.time.Clock()

# Colors
WALL = (65, 65, 90)
FLOOR = (25, 25, 40)
PLAYER = (80, 200, 150)


# Generate a random maze using DFS
def generate_maze():
    maze = [[1 for x in range(COLS)]
            for y in range(ROWS)]

    def dfs(x, y):
        maze[y][x] = 0

        directions = [
            (0, -2),
            (0, 2),
            (-2, 0),
            (2, 0)
        ]

        random.shuffle(directions)

        for dx, dy in directions:
            nx = x + dx
            ny = y + dy

            if (0 < nx < COLS - 1
                    and 0 < ny < ROWS - 1
                    and maze[ny][nx] == 1):

                maze[y + dy // 2][x + dx // 2] = 0

                dfs(nx, ny)

    dfs(1, 1)
    return maze


maze = generate_maze()

player_x = 1
player_y = 1

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            new_x = player_x
            new_y = player_y

            # Player movement
            if event.key in (pygame.K_LEFT, pygame.K_a):
                new_x -= 1

            elif event.key in (pygame.K_RIGHT, pygame.K_d):
                new_x += 1

            elif event.key in (pygame.K_UP, pygame.K_w):
                new_y -= 1

            elif event.key in (pygame.K_DOWN, pygame.K_s):
                new_y += 1

            # Generate a new maze
            elif event.key == pygame.K_r:
                maze = generate_maze()
                player_x = 1
                player_y = 1
                continue

            # Wall collision
            if (0 <= new_x < COLS
                    and 0 <= new_y < ROWS
                    and maze[new_y][new_x] == 0):

                player_x = new_x
                player_y = new_y

    screen.fill(FLOOR)

    # Draw maze
    for y in range(ROWS):
        for x in range(COLS):

            if maze[y][x] == 1:
                pygame.draw.rect(
                    screen,
                    WALL,
                    (x * CELL, y * CELL, CELL, CELL)
                )

    # Draw player
    pygame.draw.rect(
        screen,
        PLAYER,
        (
            player_x * CELL + 5,
            player_y * CELL + 5,
            CELL - 10,
            CELL - 10
        ),
        border_radius=5
    )

    pygame.display.flip()

pygame.quit()
