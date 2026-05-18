import pygame
import random
import os

class PowerUp(pygame.sprite.Sprite):

    def __init__(self, screen, center, kind):

        super().__init__()

        self.screen = screen
        self.kind = kind

        # 🔫 bullet upgrade
        if kind == "bullet":
            image_name = "giftbox.png"

        # ✈️ clone upgrade
        else:
            image_name = "giftbox.png"

        self.image = pygame.image.load(
            os.path.join(image_name)
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (35, 35)
        )

        self.rect = self.image.get_rect(
            center=center
        )

        self.speed = 3

    def update(self):

        self.rect.y += self.speed

        if self.rect.top > 600:
            self.kill()