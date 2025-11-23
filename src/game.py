import pygame
import sys
from .settings import *
from .camera import Camera
from .tile import Tile
from .maps.level1 import LEVEL_1
from .maps.level2 import LEVEL_2
from .maps.level3 import LEVEL_3
from .ui import UI
from .entities.door import Door
from .entities.enemy import Enemy
from .entities.item import Item
from .entities.player import Player

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(TITLE)
        self.clock = pygame.time.Clock()
        self.running = True
        self.current_level_index = 0
        self.levels = [LEVEL_1, LEVEL_2, LEVEL_3]

    def new(self):
        # Initialize a new game
        # Save player stats if advancing levels (and not game over)
        old_stats = None
        if hasattr(self, 'player') and self.player.lives > 0:
            old_stats = {
                'health': self.player.health,
                'lives': self.player.lives,
                'score': self.player.score
            }

        self.all_sprites = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.doors = pygame.sprite.Group()
        
        level_data = self.levels[self.current_level_index]

        player_spawned = False
        for row, tiles in enumerate(level_data):
            for col, tile in enumerate(tiles):
                if tile == '.':
                    Tile(self, col, row, 'wall')
                if tile == 'P':
                    self.player = Player(self, col, row)
                    player_spawned = True
                if tile == 'E':
                    Enemy(self, col, row)
                if tile == 'T':
                    Item(self, col, row, 'treasure')
                if tile == 'D':
                    Door(self, col, row)
        
        if not player_spawned:
             self.player = Player(self, 5, 5) # Default if no P in map

        # Restore stats if applicable
        if old_stats:
            self.player.health = old_stats['health']
            self.player.lives = old_stats['lives']
            self.player.score = old_stats['score']

        # Safety check: Ensure no entity is stuck in a wall
        for sprite in self.enemies.sprites() + self.items.sprites() + self.doors.sprites() + [self.player]:
            if pygame.sprite.spritecollideany(sprite, self.walls):
                print(f"WARNING: Sprite {sprite} spawned inside a wall at ({sprite.rect.x}, {sprite.rect.y})")

        self.camera = Camera(len(level_data[0]) * TILESIZE, len(level_data) * TILESIZE)
        self.ui = UI(self)
        self.run()

    def run(self):
        # Game loop
        self.playing = True
        while self.playing:
            self.dt = self.clock.tick(FPS) / 1000
            self.events()
            self.update()
            self.draw()

    def update(self):
        # Game loop - Update
        self.all_sprites.update()
        self.camera.update(self.player)
        
        # Enemy hits player
        hits = pygame.sprite.spritecollide(self.player, self.enemies, False)
        for hit in hits:
            now = pygame.time.get_ticks()
            if now - self.player.last_attack_time < 200:
                hit.take_damage(1)
                # Bounce back safely
                dx = -1 if self.player.vx > 0 else 1 if self.player.vx < 0 else 0
                dy = -1 if self.player.vy > 0 else 1 if self.player.vy < 0 else 0
                self.player.move_with_collisions(dx, dy)
            else:
                self.player.take_damage(1)
                # Push player back safely to avoid instant death
                dx = -1 if self.player.vx > 0 else 1 if self.player.vx < 0 else 0
                dy = -1 if self.player.vy > 0 else 1 if self.player.vy < 0 else 0
                self.player.move_with_collisions(dx, dy)

        # Player collects items
        hits = pygame.sprite.spritecollide(self.player, self.items, True)
        for hit in hits:
            if hit.type == 'treasure':
                self.player.score += 100
            elif hit.type == 'potion':
                self.player.health = min(100, self.player.health + 20)
            elif hit.type == 'weapon':
                # Implement weapon upgrade logic here
                pass

        # Player enters door
        hits = pygame.sprite.spritecollide(self.player, self.doors, False)
        for hit in hits:
            if len(self.items) == 0:
                self.current_level_index += 1
                if self.current_level_index >= len(self.levels):
                    self.current_level_index = 0 # Loop back to level 1 or show victory screen
                self.playing = False # Stop current loop to start new level

    def events(self):
        # Game loop - Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if self.playing:
                    self.playing = False
                self.running = False

    def draw(self):
        # Game loop - Draw
        self.screen.fill(BLACK)
        for sprite in self.all_sprites:
            self.screen.blit(sprite.image, self.camera.apply(sprite))
        self.ui.draw(self.screen)
        pygame.display.flip()

    def show_start_screen(self):
        pass

    def show_go_screen(self):
        # Only show if player died
        if self.player.lives > 0:
            return
        
        self.screen.fill(BLACK)
        font = pygame.font.SysFont("Arial", 64)
        text = font.render("GAME OVER", True, RED)
        text_rect = text.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        self.screen.blit(text, text_rect)
        
        font_small = pygame.font.SysFont("Arial", 24)
        text_small = font_small.render("Press any key to restart", True, WHITE)
        text_small_rect = text_small.get_rect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2 + 60))
        self.screen.blit(text_small, text_small_rect)
        
        pygame.display.flip()
        
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    waiting = False
                    self.running = False
                if event.type == pygame.KEYUP:
                    waiting = False
                    self.current_level_index = 0 # Reset to level 1
