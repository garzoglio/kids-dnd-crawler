import pygame
from .settings import *

class UI:
    def __init__(self, game):
        self.game = game
        self.font = pygame.font.SysFont("Arial", 20)

    def draw(self, screen):
        # Health Bar
        pygame.draw.rect(screen, RED, (10, 10, 100, 20))
        pygame.draw.rect(screen, GREEN, (10, 10, self.game.player.health, 20))
        pygame.draw.rect(screen, WHITE, (10, 10, 100, 20), 2)

        # Lives
        lives_text = self.font.render(f"Lives: {self.game.player.lives}", True, WHITE)
        screen.blit(lives_text, (120, 10))

        # Score
        score_text = self.font.render(f"Score: {self.game.player.score}", True, WHITE)
        screen.blit(score_text, (SCREEN_WIDTH - 120, 10))
