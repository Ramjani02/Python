#Example 4: (Puzzle Game)
import pygame, sys, random, time

pygame.init()
WIDTH, HEIGHT = 400, 500
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🧩 Color Match Puzzle")

clock = pygame.time.Clock()
font = pygame.font.SysFont("arial", 24)

# Colors
colors = [
    (255, 0, 0),    # Red
    (0, 255, 0),    # Green
    (0, 0, 255),    # Blue
    (255, 255, 0),  # Yellow
    (255, 0, 255)   # Magenta
]

# Create grid
ROWS, COLS = 5, 5
grid = [[random.choice(colors) for _ in range(COLS)] for _ in range(ROWS)]
target_color = random.choice(colors)

score = 0
start_time = time.time()
TIME_LIMIT = 60  # seconds

def draw_grid():
    for r in range(ROWS):
        for c in range(COLS):
            pygame.draw.rect(screen, grid[r][c], (c*80, r*80 + 80, 80, 80))
            pygame.draw.rect(screen, (0, 0, 0), (c*80, r*80 + 80, 80, 80), 2)

def check_win():
    # Win if all blocks are the same color
    first = grid[0][0]
    for row in grid:
        for col in row:
            if col != first:
                return False
    return True

running = True
while running:
    screen.fill((240, 240, 240))

    # Timer
    elapsed = int(time.time() - start_time)
    remaining = max(0, TIME_LIMIT - elapsed)

    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); sys.exit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            if 80 <= y <= 480:
                r, c = (y - 80)//80, x//80
                grid[r][c] = target_color
                score += 10
                if check_win():
                    target_color = random.choice(colors)
                    score += 100  # bonus for win
                    grid = [[random.choice(colors) for _ in range(COLS)] for _ in range(ROWS)]

    # Draw everything
    pygame.draw.rect(screen, target_color, (150, 10, 100, 50))
    pygame.draw.rect(screen, (0, 0, 0), (150, 10, 100, 50), 2)
    draw_grid()

    # Text info
    text = font.render(f"Target Color", True, (0, 0, 0))
    screen.blit(text, (140, 65))

    score_text = font.render(f"Score: {score}", True, (0, 0, 0))
    timer_text = font.render(f"Time Left: {remaining}s", True, (255, 0, 0))
    screen.blit(score_text, (10, 10))
    screen.blit(timer_text, (250, 10))

    # Check time over
    if remaining <= 0:
        over_text = font.render("⏰ Time Up! Game Over!", True, (255, 0, 0))
        screen.blit(over_text, (80, 450))
        pygame.display.flip()
        pygame.time.wait(3000)
        running = False

    pygame.display.flip()
    clock.tick(30)