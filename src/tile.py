import pygame
from .settings import *

class Tile(pygame.sprite.Sprite):
    def __init__(self, game, x, y, type):
        self.groups = game.all_sprites, game.walls
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pygame.Surface((TILESIZE, TILESIZE))
        if type == 'wall':
            self.image.fill(DARK_GREY)
        else:
            self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE
