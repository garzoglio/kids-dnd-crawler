import pygame
from ..settings import *

class Entity(pygame.sprite.Sprite):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pygame.Surface((TILESIZE, TILESIZE))
        self.image.fill(WHITE)
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE

    def move_with_collisions(self, dx, dy):
        # Move along x axis
        self.x += dx
        self.rect.x = self.x * TILESIZE
        for wall in self.game.walls:
            if self.rect.colliderect(wall.rect):
                if dx > 0: # Moving right; Hit left side of wall
                    self.rect.right = wall.rect.left
                    self.x = self.rect.x / TILESIZE
                if dx < 0: # Moving left; Hit right side of wall
                    self.rect.left = wall.rect.right
                    self.x = self.rect.x / TILESIZE

        # Move along y axis
        self.y += dy
        self.rect.y = self.y * TILESIZE
        for wall in self.game.walls:
            if self.rect.colliderect(wall.rect):
                if dy > 0: # Moving down; Hit top of wall
                    self.rect.bottom = wall.rect.top
                    self.y = self.rect.y / TILESIZE
                if dy < 0: # Moving up; Hit bottom of wall
                    self.rect.top = wall.rect.bottom
                    self.y = self.rect.y / TILESIZE

    def update(self):
        pass
