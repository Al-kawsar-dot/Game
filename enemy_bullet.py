import pygame
import os

BASE_DIR = os.path.dirname(__file__)

class EnemyBullet(pygame.sprite.Sprite):
    def __init__(self, screen, enemy):
        super().__init__()

        self.screen = screen

        self.image = pygame.image.load(
            os.path.join("bullet.png")
        ).convert_alpha()

        self.image = pygame.transform.scale(self.image, (10,15))

        self.rect = self.image.get_rect(midtop=enemy.rect.midbottom)

        self.speed = min(enemy.speed + 1, 3)

    def update(self):
        self.rect.y += self.speed

        if self.rect.top > 600:
            self.kill()