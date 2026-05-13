import pygame
import os
import random

class Cloud:
    def __init__(self, screen):
        self.screen = screen

        self.image = pygame.image.load(
            os.path.join("space.png")
        ).convert_alpha()

        self.image = pygame.transform.scale(self.image, (80, 50))

        self.x = random.randint(0, 800)
        self.y = random.randint(-200, -50)

        self.speed = random.uniform(1, 2)

    def update(self):
        self.y += self.speed

        if self.y > 600:
            self.y = random.randint(-200, -50)
            self.x = random.randint(0, 800)

    def draw(self):
        self.screen.blit(self.image, (self.x, self.y))