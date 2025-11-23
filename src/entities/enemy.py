import pygame
import random
from ..settings import *
from .entity import Entity

class Enemy(Entity):
    def __init__(self, game, x, y):
        self.groups = game.all_sprites, game.enemies
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = pygame.Surface((TILESIZE, TILESIZE))
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.x = x
        self.y = y
        self.rect.x = x * TILESIZE
        self.rect.y = y * TILESIZE
        self.speed = 0.1 
        self.health = 5

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.kill()
            self.game.player.score += 10

    def update(self):
        # Basic AI: Move towards player
        dx = self.game.player.x - self.x
        dy = self.game.player.y - self.y
        dist = (dx**2 + dy**2)**0.5

        if dist != 0:
            dx = dx / dist
            dy = dy / dist
        
        self.move_with_collisions(dx * self.speed, dy * self.speed)
