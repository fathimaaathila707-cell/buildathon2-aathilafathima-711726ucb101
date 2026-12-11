import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

paddle = pygame.Rect(350, 550, 100, 20)    # x, y, width, height
ball = pygame.Rect(random.randint(0, WIDTH - 30), 0, 30, 30)
ball_speed = 5
score = 0
misses = 0

running = True

while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # UPDATE
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        paddle.x -= 8
    if keys[pygame.K_RIGHT]:
        paddle.x += 8
    paddle.clamp_ip(screen.get_rect())     # stay inside the window

    ball.y += ball_speed

    # Catch check (ball touches paddle)
    if ball.colliderect(paddle):
        score += 1
        ball_speed += 0.25
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    # Missed check (fell off the bottom)
    elif ball.top > HEIGHT:
        misses += 1
        ball.topleft = (random.randint(0, WIDTH - 30), 0)

    # DRAW
    screen.fill((20, 20, 35))
    pygame.draw.ellipse(screen, (255, 200, 0), ball)
    pygame.draw.rect(screen, (0, 200, 255), paddle, border_radius=6)

    score_text = font.render(f"Score: {score}   Misses: {misses}", True, (255, 255, 255))
    screen.blit(score_text, (15, 15))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()