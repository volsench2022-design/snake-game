import pygame
import random

# ---------------- INIT ----------------
pygame.init()

WIDTH, HEIGHT = 900, 600
CELL = 20

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# ---------------- COLORS ----------------
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 60, 60)
BLACK = (20, 20, 20)
GRAY = (40, 40, 40)

# ---------------- SNAKE ----------------
class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.body = [(10, 10), (9, 10), (8, 10)]
        self.dir = (1, 0)
        self.grow = False
        self.alive = True
        self.score = 0

    def move(self):
        head_x, head_y = self.body[0]
        dx, dy = self.dir

        new_head = (head_x + dx, head_y + dy)

        # wall collision
        if (new_head[0] < 0 or new_head[0] >= WIDTH // CELL or
            new_head[1] < 0 or new_head[1] >= HEIGHT // CELL):
            self.alive = False
            return

        # self collision
        if new_head in self.body:
            self.alive = False
            return

        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def draw(self):
        for i, (x, y) in enumerate(self.body):
            color = GREEN if i == 0 else (0, 180, 0)
            pygame.draw.rect(screen, color,
                             (x * CELL, y * CELL, CELL, CELL))

# ---------------- FOOD ----------------
class Food:
    def __init__(self):
        self.spawn()

    def spawn(self):
        self.pos = (random.randint(0, WIDTH // CELL - 1),
                    random.randint(0, HEIGHT // CELL - 1))

    def draw(self):
        pygame.draw.rect(screen, RED,
                         (self.pos[0] * CELL, self.pos[1] * CELL, CELL, CELL))

# ---------------- GAME ----------------
def game():
    snake = Snake()
    food = Food()

    speed = 10

    running = True
    while running:
        clock.tick(speed)
        screen.fill(BLACK)

        # events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and snake.dir != (0, 1):
                    snake.dir = (0, -1)
                if event.key == pygame.K_DOWN and snake.dir != (0, -1):
                    snake.dir = (0, 1)
                if event.key == pygame.K_LEFT and snake.dir != (1, 0):
                    snake.dir = (-1, 0)
                if event.key == pygame.K_RIGHT and snake.dir != (-1, 0):
                    snake.dir = (1, 0)

        if snake.alive:
            snake.move()

            # eat food
            if snake.body[0] == food.pos:
                snake.grow = True
                snake.score += 10
                food.spawn()

                # difficulty increase
                speed = 10 + snake.score // 50

        # draw grid
        for x in range(0, WIDTH, CELL):
            pygame.draw.line(screen, GRAY, (x, 0), (x, HEIGHT))
        for y in range(0, HEIGHT, CELL):
            pygame.draw.line(screen, GRAY, (0, y), (WIDTH, y))

        snake.draw()
        food.draw()

        # score
        font = pygame.font.SysFont("Arial", 24)
        text = font.render(f"Score: {snake.score}", True, WHITE)
        screen.blit(text, (10, 10))

        # game over
        if not snake.alive:
            over = font.render("GAME OVER - Press R", True, RED)
            screen.blit(over, (WIDTH // 2 - 100, HEIGHT // 2))

            keys = pygame.key.get_pressed()
            if keys[pygame.K_r]:
                snake.reset()
                food.spawn()
                speed = 10

        pygame.display.flip()

    pygame.quit()

# ---------------- START ----------------
if __name__ == "__main__":
    game()