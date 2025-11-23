import pygame
from ..settings import *
from .entity import Entity

class Player(Entity):
    def __init__(self, game, x, y):
        super().__init__(game, x, y)
        self.image.fill(GREEN)
        self.vx = 0
        self.vy = 0
        self.health = 100
        self.lives = 3
        self.damage = 1  # damage per attack, can be changed by weapons
        self.score = 0  # track player score
        self.last_attack_time = 0

    def get_keys(self):
        self.vx, self.vy = 0, 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.vy = -PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.vy = PLAYER_SPEED
        if keys[pygame.K_SPACE]:
            self.attack()

    def attack(self):
        now = pygame.time.get_ticks()
        if now - self.last_attack_time > 500:
            self.last_attack_time = now
            # Simple attack: check for enemies nearby
            for enemy in self.game.enemies:
                if (abs(enemy.rect.centerx - self.rect.centerx) < TILESIZE * 1.5 and
                    abs(enemy.rect.centery - self.rect.centery) < TILESIZE * 1.5):
                    enemy.take_damage(self.damage)
                    if not enemy.alive():
                        self.score += 10

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            self.lives -= 1
            self.health = 100
            if self.lives <= 0:
                self.game.playing = False # Game Over

    def move(self, dx=0, dy=0):
        if dx != 0 or dy != 0:
            self.move_with_collisions(dx, dy)

    def update(self):
        self.get_keys()
        self.move(self.vx, self.vy)
