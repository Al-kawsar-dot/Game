import pygame
import os


class Missile(pygame.sprite.Sprite):

    def __init__(self, screen, ship):

        super().__init__()

        self.screen = screen

        self.image = pygame.image.load(
            os.path.join("missile.png")
        ).convert_alpha()

        # 🚀 bigger missile hitbox
        self.image = pygame.transform.scale(
            self.image,
            (28, 50)
        )

        self.rect = self.image.get_rect(
            midbottom=ship.rect.midtop
        )

        # 🎯 float position
        self.pos_y = float(self.rect.y)

        # 🚀 speed
        self.speed = -5

    def update(self):

        # smooth movement
        self.pos_y += self.speed

        self.rect.y = int(self.pos_y)

        # remove offscreen
        if self.rect.bottom < 0:

            self.kill()