#Example 3: (Platformer Game)
import pygame, sys

pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🧱 Platformer Jump Game with Levels")

clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 28, True)

# Player setup
player = pygame.Rect(50, 300, 40, 40)
velocity_y = 0
on_ground = False
level = 1

# Platform data for each level
levels = {
    1: [pygame.Rect(0, 350, 600, 50),
        pygame.Rect(200, 250, 100, 20),
        pygame.Rect(400, 180, 100, 20)],
    2: [pygame.Rect(0, 350, 600, 50),
        pygame.Rect(150, 280, 100, 20),
        pygame.Rect(350, 200, 100, 20),
        pygame.Rect(500, 120, 80, 20)],
    3: [pygame.Rect(0, 350, 600, 50),
        pygame.Rect(100, 260, 100, 20),
        pygame.Rect(300, 180, 100, 20),
        pygame.Rect(480, 100, 80, 20)]
}

# Start with level 1
platforms = levels[level]

# Game loop
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player.x -= 5
    if keys[pygame.K_RIGHT]:
        player.x += 5

    # Jump
    if keys[pygame.K_SPACE] and on_ground:
        velocity_y = -12
        on_ground = False

    # Gravity
    velocity_y += 0.5
    player.y += velocity_y

    # Collision detection
    on_ground = False
    for plat in platforms:
        if player.colliderect(plat) and velocity_y >= 0:
            player.bottom = plat.top
            velocity_y = 0
            on_ground = True

    # Move to next level when reaching right edge
    if player.x > WIDTH:
        level += 1
        if level > len(levels):
            # Game completed
            screen.fill((0, 0, 0))
            win_text = font.render("🎉 You Win! Game Complete 🎉", True, (255, 255, 0))
            screen.blit(win_text, (80, 180))
            pygame.display.flip()
            pygame.time.delay(3000)
            pygame.quit()
            sys.exit()
        else:
            player.x = 0
            player.y = 300
            platforms = levels[level]

    # If player falls below screen → restart current level
    if player.y > HEIGHT:
        player.x, player.y = 50, 300
        velocity_y = 0

    # Draw
    screen.fill((135, 206, 250))
    pygame.draw.rect(screen, (255, 100, 100), player)
    for plat in platforms:
        pygame.draw.rect(screen, (50, 205, 50), plat)

    # Display current level
    level_text = font.render(f"Level: {level}", True, (0, 0, 0))
    screen.blit(level_text, (10, 10))

    pygame.display.flip()
    clock.tick(60)
