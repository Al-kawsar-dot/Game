import pygame
import random

from boss_fire import BossFire
from boss_bullet import BossBullet


class BossEnemy(pygame.sprite.Sprite):

    def __init__(self, screen, level):

        super().__init__()

        self.screen = screen

        # 👑 boss image
        self.image = pygame.image.load(
            "boss.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (140, 100)
        )

        self.rect = self.image.get_rect(
            center=(400, 120)
        )

        # ❤️ health
        self.max_health = 20 + (level * 10)
        self.health = self.max_health

        # 🚀 movement
        self.speed_x = 3
        self.speed_y = 2

        # 🎲 movement timer
        self.move_timer = pygame.time.get_ticks()
        self.move_delay = 2000

        # 🔥 fire group
        self.fire_group = pygame.sprite.Group()

        # 🔫 bullet group
        self.bullet_group = pygame.sprite.Group()

        # ⏱ attack timers
        self.last_fire = pygame.time.get_ticks()
        self.fire_delay = 2500

        self.last_bullet = pygame.time.get_ticks()
        self.bullet_delay = 1200

    # =========================
    # 🎯 FIRE ATTACK
    # =========================
    def shoot(self, player):

        current_time = pygame.time.get_ticks()

        if current_time - self.last_fire > self.fire_delay:

            dx = (
                player.rect.centerx
                - self.rect.centerx
            )

            dy = (
                player.rect.centery
                - self.rect.centery
            )

            distance = max(
                1,
                (dx**2 + dy**2) ** 0.5
            )

            dx /= distance
            dy /= distance

            fire = BossFire(
                self.rect.centerx,
                self.rect.bottom,
                dx,
                dy
            )

            self.fire_group.add(fire)

            self.last_fire = current_time

    # =========================
    # 🔫 BULLET ATTACK
    # =========================
    def normal_shoot(self):

        current_time = pygame.time.get_ticks()

        if (
            current_time - self.last_bullet
            > self.bullet_delay
        ):

            bullet1 = BossBullet(
                self.rect.centerx - 30,
                self.rect.bottom
            )

            bullet2 = BossBullet(
                self.rect.centerx + 30,
                self.rect.bottom
            )

            self.bullet_group.add(
                bullet1,
                bullet2
            )

            self.last_bullet = current_time

    # =========================
    # 🧠 AI MOVEMENT
    # =========================
    def move_ai(self):

        current_time = pygame.time.get_ticks()

        # 🎲 random direction
        if (
            current_time - self.move_timer
            > self.move_delay
        ):

            self.speed_x = random.choice(
                [-4, -3, 3, 4]
            )

            self.speed_y = random.choice(
                [-2, -1, 1, 2]
            )

            self.move_timer = current_time

        # 🚀 movement
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y

        # ↔ horizontal bounce
        if (
            self.rect.left <= 0
            or self.rect.right >= 800
        ):

            self.speed_x *= -1

        # ↕ vertical bounce
        if (
            self.rect.top <= 20
            or self.rect.bottom >= 250
        ):

            self.speed_y *= -1

    # =========================
    # 🎮 UPDATE
    # =========================
    def update(self, player):

        # 🧠 movement
        self.move_ai()

        # 🔫 bullet attack
        self.normal_shoot()

        # 🔥 fire attack
        self.shoot(player)

        # 🔄 update groups
        self.bullet_group.update()
        self.fire_group.update()

    # =========================
    # 💥 DAMAGE
    # =========================
    def take_damage(self, amount):

        self.health -= amount

    # =========================
    # 🎨 DRAW
    # =========================
    def draw(self):

        # 👑 boss
        self.screen.blit(
            self.image,
            self.rect
        )

        # 🔫 bullets
        self.bullet_group.draw(
            self.screen
        )

        # 🔥 fires
        self.fire_group.draw(
            self.screen
        )

        # ❤️ health bar
        bar_width = 140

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
                self.rect.y - 15,
                bar_width,
                10
            )
        )

        # 🟢 current health
        pygame.draw.rect(
            self.screen,
            (0, 255, 0),
            (
                self.rect.x,
                self.rect.y - 15,
                health_width,
                10
            )
        )