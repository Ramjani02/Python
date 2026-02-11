import pygame, sys, random

# Initialize pygame
pygame.init()
clock = pygame.time.Clock()

# Screen setup
WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Real Road Car Racing 🚗💨")

# Colors
ROAD_GRAY = (60, 60, 60)
GRASS_GREEN = (34, 139, 34)
LANE_WHITE = (255, 255, 255)
CAR_BLUE = (0, 102, 255)
ENEMY_RED = (255, 50, 50)

# Player and enemy setup
player = pygame.Rect(180, 500, 40, 80)
enemy = pygame.Rect(random.randint(70, 290), -100, 40, 80)
speed = 5
enemy_speed = 6
score = 0

# Road lanes (white dashed lines)
road_lines = [pygame.Rect(195, y, 10, 80) for y in range(0, HEIGHT, 120)]

# Font
font = pygame.font.SysFont("Arial", 36, True)

# Background road pattern
def draw_background():
    # Grass on both sides
    pygame.draw.rect(screen, GRASS_GREEN, (0, 0, 60, HEIGHT))
    pygame.draw.rect(screen, GRASS_GREEN, (340, 0, 60, HEIGHT))
    # Main road
    pygame.draw.rect(screen, ROAD_GRAY, (60, 0, 280, HEIGHT))
    # Center lane lines
    for line in road_lines:
        pygame.draw.rect(screen, LANE_WHITE, line)

# Game loop
running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.x > 70:
        player.x -= speed
    if keys[pygame.K_RIGHT] and player.x < 290:
        player.x += speed
    if keys[pygame.K_UP] and player.y > 100:
        player.y -= speed     # Move forward
    if keys[pygame.K_DOWN] and player.y < 520:
        player.y += speed     # Move backward

    # Move enemy downward
    enemy.y += enemy_speed
    if enemy.y > HEIGHT:
        enemy.y = -100
        enemy.x = random.randint(70, 290)
        score += 1
        if score % 5 == 0:
            enemy_speed += 1  # Increase difficulty

    # Move lane lines for animation
    for line in road_lines:
        line.y += 10
        if line.y > HEIGHT:
            line.y = -100

    # Collision detection
    if player.colliderect(enemy):
        screen.fill((0, 0, 0))
        over_text = font.render("💥 Game Over 💥", True, (255, 0, 0))
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(over_text, (80, 250))
        screen.blit(score_text, (140, 300))
        pygame.display.flip()
        pygame.time.delay(2500)
        pygame.quit()
        sys.exit()

    # Draw everything
    draw_background()
    pygame.draw.rect(screen, CAR_BLUE, player, border_radius=8)
    pygame.draw.rect(screen, ENEMY_RED, enemy, border_radius=8)

    # Score display
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)