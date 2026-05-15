import pygame
import os


class BossBullet(pygame.sprite.Sprite):

    def __init__(self, x, y):

        super().__init__()

        # 🔫 bullet image
        self.image = pygame.image.load(
            os.path.join(
                "bullet.png"
            )
        ).convert_alpha()

        # 📏 resize
        self.image = pygame.transform.scale(
            self.image,
            (10, 20)
        )

        self.rect = self.image.get_rect(
            center=(x, y)
        )

        # 🚀 speed
        self.speed = 3

    def update(self):

        self.rect.y += self.speed

        # ❌ remove offscreen
        if self.rect.top > 700:

            self.kill()