import pygame
from ..settings import *
from .entity import Entity

class Item(Entity):
    def __init__(self, game, x, y, type):
        self.groups = game.all_sprites, game.items
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pygame.Surface((TILESIZE, TILESIZE))
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE
        self.type = type
        if type == 'treasure':
            self.image.fill(YELLOW)
        elif type == 'weapon':
            self.image.fill(BLUE)
        elif type == 'potion':
            self.image.fill(GREEN)

YELLOW = (255, 255, 0)
