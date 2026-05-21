# # Advanced Snake Game (Python + Pygame)

# A modern Snake game built with Python and Pygame.

# Features:

# * Smooth movement
# * Multiple difficulty levels
# * Beautiful graphics and UI
# * Score system
# * Level progression
# * Animated food
# * Gradient background
# * Sound support ready
# * Game Over screen
# * Pause system
# * FPS optimized

# ---

# # Install Pygame

# ```bash
# python -c "import pygame; pygame.init(); pygame.display.set_mode((500,400)); input('window open test')"
# ```

# ---

# # Run the Game

# Save this file as:

# ```bash
# snake_game.py
# ```

# Run:

# ```bash
# python snake_game.py
# ```

# ---

# # Full Game Code

# ```python
import pygame
import random
import math

# =========================
# INIT
# =========================
pygame.init()
pygame.mixer.init()

WIDTH = 900
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ultimate Snake Game")

clock = pygame.time.Clock()

# =========================
# COLORS
# =========================
BLACK = (10, 10, 20)
WHITE = (255, 255, 255)
GREEN = (0, 255, 100)
DARK_GREEN = (0, 180, 80)
RED = (255, 70, 70)
YELLOW = (255, 220, 50)
BLUE = (80, 170, 255)
PURPLE = (180, 90, 255)
GRID = (40, 40, 60)

# =========================
# GRID SETTINGS
# =========================
CELL_SIZE = 25
GRID_WIDTH = WIDTH // CELL_SIZE
GRID_HEIGHT = HEIGHT // CELL_SIZE

# =========================
# FONTS
# =========================
font_big = pygame.font.SysFont("arial", 52, bold=True)
font_medium = pygame.font.SysFont("arial", 32, bold=True)
font_small = pygame.font.SysFont("consolas", 24)

# =========================
# DIFFICULTY SETTINGS
# =========================
DIFFICULTIES = {
    "Easy": 10,
    "Medium": 15,
    "Hard": 22,
    "Extreme": 30
}

current_difficulty = "Medium"
game_speed = DIFFICULTIES[current_difficulty]
RENDER_FPS = 120

# =========================
# SNAKE CLASS
# =========================
class Snake:
    def __init__(self):
        self.reset()

    def reset(self):
        self.body = [(10, 10), (9, 10), (8, 10)]
        self.direction = (1, 0)
        self.grow = False
        self.alive = True
        self.score = 0
        self.level = 1

    def move(self):
        head_x, head_y = self.body[0]
        dx, dy = self.direction

        new_head = (head_x + dx, head_y + dy)

        # Wall collision
        if (
            new_head[0] < 0 or
            new_head[0] >= GRID_WIDTH or
            new_head[1] < 0 or
            new_head[1] >= GRID_HEIGHT
        ):
            self.alive = False
            return

        # Self collision
        if new_head in self.body:
            self.alive = False
            return

        self.body.insert(0, new_head)

        if not self.grow:
            self.body.pop()
        else:
            self.grow = False

    def draw(self):
        for i, segment in enumerate(self.body):
            x = segment[0] * CELL_SIZE
            y = segment[1] * CELL_SIZE

            # Gradient body color
            color_factor = max(80, 255 - i * 8)
            color = (0, color_factor, 120)

            pygame.draw.rect(
                screen,
                color,
                (x + 2, y + 2, CELL_SIZE - 4, CELL_SIZE - 4),
                border_radius=8
            )

        # Snake eyes
        head_x, head_y = self.body[0]
        hx = head_x * CELL_SIZE
        hy = head_y * CELL_SIZE

        pygame.draw.circle(screen, WHITE, (hx + 8, hy + 10), 3)
        pygame.draw.circle(screen, WHITE, (hx + 17, hy + 10), 3)

# =========================
# FOOD CLASS
# =========================
class Food:
    def __init__(self):
        self.randomize()
        self.animation = 0

    def randomize(self, snake_body=None):
        while True:
            position = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1)
            )
            if snake_body and position in snake_body:
                continue
            self.position = position
            break

    def draw(self):
        self.animation += 0.1

        pulse = math.sin(self.animation) * 3

        x = self.position[0] * CELL_SIZE
        y = self.position[1] * CELL_SIZE

        pygame.draw.circle(
            screen,
            RED,
            (x + CELL_SIZE // 2, y + CELL_SIZE // 2),
            int(CELL_SIZE // 2 - 3 + pulse)
        )

        pygame.draw.circle(
            screen,
            YELLOW,
            (x + CELL_SIZE // 2 - 4, y + CELL_SIZE // 2 - 4),
            4
        )

# =========================
# DRAW GRID
# =========================
def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID, (x, 0), (x, HEIGHT))

    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID, (0, y), (WIDTH, y))

# =========================
# GRADIENT BACKGROUND
# =========================
def draw_background():
    for y in range(HEIGHT):
        color = (
            15,
            15 + y // 20,
            30 + y // 15
        )
        pygame.draw.line(screen, color, (0, y), (WIDTH, y))

# =========================
# UI
# =========================
def draw_ui(snake, fps):
    score_text = font_medium.render(f"Score: {snake.score}", True, WHITE)
    level_text = font_medium.render(f"Level: {snake.level}", True, BLUE)
    diff_text = font_small.render(f"Difficulty: {current_difficulty}", True, YELLOW)
    fps_text = font_small.render(f"FPS: {fps}", True, WHITE)

    screen.blit(score_text, (20, 15))
    screen.blit(level_text, (250, 15))
    screen.blit(diff_text, (500, 22))
    screen.blit(fps_text, (WIDTH - fps_text.get_width() - 20, 15))

# =========================
# GAME OVER SCREEN
# =========================
def game_over_screen(snake):
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))

    game_over = font_big.render("GAME OVER", True, RED)
    score = font_medium.render(f"Final Score: {snake.score}", True, WHITE)
    restart = font_small.render("Press R to Restart", True, GREEN)
    quit_text = font_small.render("Press ESC to Quit", True, WHITE)

    screen.blit(game_over, (WIDTH//2 - game_over.get_width()//2, 250))
    screen.blit(score, (WIDTH//2 - score.get_width()//2, 340))
    screen.blit(restart, (WIDTH//2 - restart.get_width()//2, 410))
    screen.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, 450))

# =========================
# DIFFICULTY MENU
# =========================
def difficulty_menu():
    global current_difficulty, game_speed

    selecting = True

    while selecting:
        draw_background()

        title = font_big.render("Select Difficulty", True, GREEN)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 120))

        difficulties = list(DIFFICULTIES.keys())

        for i, diff in enumerate(difficulties):
            text = font_medium.render(f"{i+1}. {diff}", True, WHITE)
            screen.blit(text, (WIDTH//2 - 100, 250 + i * 70))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    current_difficulty = "Easy"
                    selecting = False
                elif event.key == pygame.K_2:
                    current_difficulty = "Medium"
                    selecting = False
                elif event.key == pygame.K_3:
                    current_difficulty = "Hard"
                    selecting = False
                elif event.key == pygame.K_4:
                    current_difficulty = "Extreme"
                    selecting = False

    game_speed = DIFFICULTIES[current_difficulty]

# =========================
# MAIN GAME
# =========================
def main():
    global game_speed

    difficulty_menu()

    snake = Snake()
    food = Food()
    food.randomize(snake.body)

    paused = False
    move_timer = 0.0
    move_interval = 1000.0 / game_speed

    running = True

    while running:
        dt = clock.tick(RENDER_FPS)
        move_timer += dt

        # EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

                if event.key == pygame.K_p and snake.alive:
                    paused = not paused

                if snake.alive:
                    if event.key == pygame.K_UP and snake.direction != (0, 1):
                        snake.direction = (0, -1)
                    elif event.key == pygame.K_DOWN and snake.direction != (0, -1):
                        snake.direction = (0, 1)
                    elif event.key == pygame.K_LEFT and snake.direction != (1, 0):
                        snake.direction = (-1, 0)
                    elif event.key == pygame.K_RIGHT and snake.direction != (-1, 0):
                        snake.direction = (1, 0)
                elif event.key == pygame.K_r:
                    snake.reset()
                    food.randomize(snake.body)
                    game_speed = DIFFICULTIES[current_difficulty]
                    move_interval = 1000.0 / game_speed
                    paused = False

        if paused:
            draw_background()
            draw_grid()
            food.draw()
            snake.draw()
            draw_ui(snake, int(clock.get_fps()))
            pause_text = font_big.render("PAUSED", True, YELLOW)
            screen.blit(pause_text, (WIDTH//2 - pause_text.get_width()//2, HEIGHT//2 - 40))
            pygame.display.flip()
            continue

        # UPDATE
        if snake.alive and move_timer >= move_interval:
            move_timer -= move_interval
            snake.move()

            # Eat food
            if snake.body[0] == food.position:
                snake.grow = True
                snake.score += 10
                food.randomize(snake.body)

                # Level system
                snake.level = snake.score // 50 + 1

                # Speed increases, capped for stability
                game_speed = min(32, DIFFICULTIES[current_difficulty] + snake.level - 1)
                move_interval = 1000.0 / game_speed

        # DRAW
        draw_background()
        draw_grid()

        food.draw()
        snake.draw()

        draw_ui(snake, int(clock.get_fps()))

        if not snake.alive:
            game_over_screen(snake)

        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()

# # =========================
# # START
# # =========================
# main()
# ```

# ---

# # Controls

# | Key        | Action     |
# | ---------- | ---------- |
# | Arrow Keys | Move Snake |
# | P          | Pause      |
# | R          | Restart    |
# | ESC        | Quit       |

# ---

# # Future Upgrades Ideas

# You can add:

# * Boss levels
# * Multiplayer
# * Online leaderboard
# * AI enemies
# * Powerups
# * Skins
# * Particle effects
# * Background music
# * Mobile support
# * Controller support
# * Save system
# * Custom maps
# * Neon cyberpunk theme
# * Story mode
