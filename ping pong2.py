import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

WIDTH = 800
HEIGHT = 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("The Ping Pong Challenge")

clock = pygame.time.Clock()

font = pygame.font.Font(None, 50)
small_font = pygame.font.Font(None, 35)


WINNING_SCORE = 5
game_over = False

class PlayerPaddle:
    def __init__(self):
        self.rect = pygame.Rect(30, 250, 15, 100)
        self.speed = 6
        self.move_up = False
        self.move_down = False

    def update(self):
        if self.move_up:
            self.rect.y -= self.speed

        if self.move_down:
            self.rect.y += self.speed


        self.rect.top = max(0, self.rect.top)
        self.rect.bottom = min(HEIGHT, self.rect.bottom)

    def draw(self):
        pygame.draw.rect(screen, "white", self.rect)

class ComputerPaddle:
    def __init__(self):
        self.rect = pygame.Rect(755, 250, 15, 100)
        self.speed = 6
        self.move_up = False
        self.move_down = False

    def update(self):
        if self.move_up:
            self.rect.y -= self.speed

        if self.move_down:
            self.rect.y += self.speed

        self.rect.top = max(0, self.rect.top)
        self.rect.bottom = min(HEIGHT, self.rect.bottom)

    def draw(self):
        pygame.draw.rect(screen, "white", self.rect)


class Ball:
    def __init__(self):
        self.rect = pygame.Rect(390, 290, 20, 20)
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-4, 4])

    def update(self):
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y

        if self.rect.top <= 0 or self.rect.bottom >= HEIGHT:
            self.velocity_y *= -1

    def draw(self):
        pygame.draw.ellipse(screen, "white", self.rect)

    def reset(self):
        self.rect.center = (WIDTH // 2, HEIGHT // 2)
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-4, 4])


player1 = PlayerPaddle()
player2 = ComputerPaddle()
ball = Ball()

player1_score = 0
player2_score = 0


running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_UP:
                player1.move_up = True

            if event.key == pygame.K_DOWN:
                player1.move_down = True

            if event.key == pygame.K_w:
                player2.move_up = True

            if event.key == pygame.K_s:
                player2.move_down = True

        if event.type == pygame.KEYUP:

            if event.key == pygame.K_UP:
                player1.move_up = False

            if event.key == pygame.K_DOWN:
                player1.move_down = False

            if event.key == pygame.K_w:
                player2.move_up = False

            if event.key == pygame.K_s:
                player2.move_down = False

    if not game_over:

        player1.update()
        player2.update()

        ball.update()

        if ball.rect.colliderect(player1.rect) and ball.velocity_x < 0:

            ball.velocity_x *= -1
            ball.rect.left = player1.rect.right

            ball.velocity_x *= 1.05

        
        if ball.rect.colliderect(player2.rect) and ball.velocity_x > 0:

            ball.velocity_x *= -1
            ball.rect.right = player2.rect.left            
            ball.velocity_x *= 1.05

        if ball.rect.right < 0:
            player2_score += 1
            ball.reset()

        if ball.rect.left > WIDTH:
            player1_score += 1
            ball.reset()

        if player1_score >= WINNING_SCORE:
            game_over = True

    screen.fill("purple")

    
    pygame.draw.line(
        screen, "white",
        (WIDTH // 2, 0),
        (WIDTH // 2, HEIGHT), 2
    )

    player1.draw()
    player2.draw()
    ball.draw()

    score1_text = font.render(str(player1_score), True, "white")
    score2_text = font.render(str(player2_score), True, "white")

    screen.blit(score1_text, (WIDTH // 4, 30))
    screen.blit(score2_text, (WIDTH * 3 // 4, 30))

    controls1 = small_font.render("Player 1: UP / DOWN", True, "white")
    controls2 = small_font.render("Player 2: W / S", True, "white")

    screen.blit(controls1, (30, HEIGHT - 40))
    screen.blit(controls2, (WIDTH - 270, HEIGHT - 40))

    if game_over:

        if player1_score >= WINNING_SCORE:
            winner_text = "PLAYER 1 WINS!"
        else:
            winner_text = "PLAYER 2 WINS!"

        winner_message = font.render(winner_text, True, "white")
        game_over_message = small_font.render(
            "GAME OVER!", True, "white"
        )

        screen.blit(
            winner_message,
            winner_message.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        )

        screen.blit(
            game_over_message,
            game_over_message.get_rect(
                center=(WIDTH // 2, HEIGHT // 2 + 50)
            )
        )

    pygame.display.update()

pygame.quit()
sys.exit()
