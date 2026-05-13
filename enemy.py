import pygame
import os
import random


class Enemy(pygame.sprite.Sprite):

    def __init__(self, screen):

        super().__init__()

        self.screen = screen

        # 🔥 load enemy jet image
        self.image = pygame.image.load(
            os.path.join("is_jet.png")
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (50, 40)
        )

        self.rect = self.image.get_rect(
            center=(
                random.randint(50, 750),
                random.randint(50, 150)
            )
        )

        # 🚀 movement
        self.base_speed = 1

        self.speed = self.base_speed

        # ❤️ health system
        self.max_health = 3

        self.health = self.max_health

    # =====================================
    # 🎮 UPDATE
    # =====================================
    def update(self, ship, score):

        # 🚀 speed increase with score
        self.speed = min(
            1 + score * 0.08,
            4
        )

        # 🎯 follow player
        if self.rect.x < ship.rect.x:

            self.rect.x += self.speed

        elif self.rect.x > ship.rect.x:

            self.rect.x -= self.speed

        if self.rect.y < ship.rect.y:

            self.rect.y += self.speed

        elif self.rect.y > ship.rect.y:

            self.rect.y -= self.speed

    # =====================================
    # 💥 DAMAGE SYSTEM
    # =====================================
    def take_damage(self, amount):

        self.health -= amount

        # 💀 destroy enemy
        if self.health <= 0:

            self.kill()

            return True

        return False

    # =====================================
    # ❤️ DRAW HEALTH BAR
    # =====================================
    def draw_health_bar(self):

        bar_width = 40

        bar_height = 5

        health_width = int(
            (self.health / self.max_health)
            * bar_width
        )

        # 🔴 background
        pygame.draw.rect(
            self.screen,
            (255, 0, 0),
            (
                self.rect.x,
                self.rect.y - 10,
                bar_width,
                bar_height
            )
        )

        # 🟢 health
        pygame.draw.rect(
            self.screen,
            (0, 255, 0),
            (
                self.rect.x,
                self.rect.y - 10,
                health_width,
                bar_height
            )
        )