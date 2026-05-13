import pygame
import random


class HealthPack(pygame.sprite.Sprite):

    def __init__(self, screen, center):

        super().__init__()

        self.screen = screen

        # ❤️ simple heart shape using surface
        self.image = pygame.Surface((25, 25), pygame.SRCALPHA)

        pygame.draw.circle(self.image, (255, 0, 0), (8, 8), 6)
        pygame.draw.circle(self.image, (255, 0, 0), (16, 8), 6)

        pygame.draw.polygon(
            self.image,
            (255, 0, 0),
            [(2, 10), (22, 10), (12, 24)]
        )

        self.rect = self.image.get_rect(center=center)

        self.speed = 2

    def update(self):

        self.rect.y += self.speed

        # screen er niche gele delete
        if self.rect.top > 600:
            self.kill()