import pygame
import random
import sys
from collections import deque

pygame.init()

WIDTH, HEIGHT = 600, 600
GRID = 20
ROWS = WIDTH // GRID
FPS = 12

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake BFS AI")
clock = pygame.time.Clock()

BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)


def random_food(snake):
    while True:
        pos = (random.randrange(ROWS) * GRID,
               random.randrange(ROWS) * GRID)
        if pos not in snake:
            return pos


def draw_block(color, pos):
    rect = pygame.Rect(pos[0], pos[1], GRID, GRID)
    pygame.draw.rect(screen, color, rect)


def get_neighbors(node):
    x, y = node
    return [
        (x + GRID, y),
        (x - GRID, y),
        (x, y + GRID),
        (x, y - GRID)
    ]


def bfs(start, target, snake):
    queue = deque([start])
    visited = {start}
    parent = {}

    while queue:
        current = queue.popleft()

        if current == target:
            path = []
            while current != start:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path

        for neighbor in get_neighbors(current):
            x, y = neighbor
            if (0 <= x < WIDTH and
                0 <= y < HEIGHT and
                neighbor not in snake and
                neighbor not in visited):

                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    return None  # No path found


def main():
    snake = [(WIDTH // 2, HEIGHT // 2)]
    food = random_food(snake)

    while True:
        clock.tick(FPS)
        screen.fill(BLACK)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        path = bfs(snake[0], food, snake)

        if path:
            new_head = path[0]
        else:
            # fallback: try any safe move
            moves = get_neighbors(snake[0])
            safe = [m for m in moves if
                    0 <= m[0] < WIDTH and
                    0 <= m[1] < HEIGHT and
                    m not in snake]
            if not safe:
                print("Game Over")
                pygame.quit()
                sys.exit()
            new_head = safe[0]

        snake.insert(0, new_head)

        if new_head == food:
            food = random_food(snake)
        else:
            snake.pop()

        draw_block(RED, food)
        for segment in snake:
            draw_block(GREEN, segment)

        pygame.display.flip()


if __name__ == "__main__":
    main()
