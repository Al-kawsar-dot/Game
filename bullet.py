import pygame
import os

BASE_DIR = os.path.dirname(__file__)

class Bullet(pygame.sprite.Sprite):
    def __init__(self, screen, ship):
        super().__init__()

        self.screen = screen
        
        self.image = pygame.image.load(
            os.path.join("bullet.png")
        ).convert_alpha()

        self.image = pygame.transform.scale(self.image, (12, 24))

        self.rect = self.image.get_rect(midbottom=ship.rect.midtop)

        self.speed = -10

    def update(self):
        self.rect.y += self.speed

        if self.rect.bottom < 0:
            self.kill()