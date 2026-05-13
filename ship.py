import pygame
import os
import time


class Ship(pygame.sprite.Sprite):

    def __init__(self, screen, stats):

        super().__init__()

        self.screen = screen

        self.stats = stats

        # ✈️ PLAYER IMAGE
        self.image = pygame.image.load(
            os.path.join("ir_jet.png")
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (60, 50)
        )

        self.rect = self.image.get_rect(
            center=(400, 500)
        )

        # 🚀 MOVEMENT
        self.vel_x = 0
        self.vel_y = 0

        self.acc = 0.5
        self.friction = 0.90

        self.max_speed = 6

        # 🛡 SHIELD SYSTEM
        self.invincible = False

        self.invincible_time = 0

        self.invincible_duration = 1.5

    # 💀 DAMAGE
    def take_damage(self, damage=1):

        current_time = time.time()

        if not self.invincible:

            self.stats.health -= damage

            # health negative jate na hoy
            if self.stats.health < 0:

                self.stats.health = 0

            self.invincible = True

            self.invincible_time = current_time

    # ❤️ HEAL
    def heal(self, amount):

        self.stats.health += amount

        if self.stats.health > self.stats.max_health:

            self.stats.health = self.stats.max_health

    # 🎮 UPDATE
    def update(self, keys):

        if keys[pygame.K_LEFT]:
            self.vel_x -= self.acc

        if keys[pygame.K_RIGHT]:
            self.vel_x += self.acc

        if keys[pygame.K_UP]:
            self.vel_y -= self.acc

        if keys[pygame.K_DOWN]:
            self.vel_y += self.acc

        # 🔥 FRICTION
        self.vel_x *= self.friction
        self.vel_y *= self.friction

        # 🚀 SPEED LIMIT
        self.vel_x = max(
            -self.max_speed,
            min(self.vel_x, self.max_speed)
        )

        self.vel_y = max(
            -self.max_speed,
            min(self.vel_y, self.max_speed)
        )

        self.rect.x += int(self.vel_x)

        self.rect.y += int(self.vel_y)

        # 🚧 SCREEN LIMIT
        self.rect.clamp_ip(
            self.screen.get_rect()
        )

        # 🛡 TURN OFF SHIELD
        if self.invincible:

            if (
                time.time() - self.invincible_time
                > self.invincible_duration
            ):

                self.invincible = False

    # 🎨 DRAW
    def draw(self):

        # ⚡ DAMAGE FLASH
        if self.invincible:

            if int(time.time() * 10) % 2 == 0:

                self.screen.blit(
                    self.image,
                    self.rect
                )

        else:

            self.screen.blit(
                self.image,
                self.rect
            )

        # ❤️ HEALTH BAR
        max_health = self.stats.max_health

        current_health = self.stats.health

        bar_width = 50
        bar_height = 6

        x = self.rect.centerx - bar_width // 2

        y = self.rect.bottom + 5

        # 🔴 BACKGROUND
        pygame.draw.rect(
            self.screen,
            (255, 0, 0),
            (x, y, bar_width, bar_height)
        )

        # 🎨 HEALTH COLOR
        if current_health > 3:

            color = (0, 255, 0)

        elif current_health > 1:

            color = (255, 165, 0)

        else:

            color = (255, 0, 0)

        health_width = int(
            (current_health / max_health)
            * bar_width
        )

        pygame.draw.rect(
            self.screen,
            color,
            (x, y, health_width, bar_height)
        )

        # 🔵 SHIELD EFFECT
        if self.invincible:

            pygame.draw.circle(
                self.screen,
                (0, 150, 255),
                self.rect.center,
                40,
                2
            )

        # 💀 GAME OVER TEXT
        if self.stats.health <= 0:

            font = pygame.font.SysFont(
                None,
                70
            )

            text = font.render(
                "GAME OVER",
                True,
                (255, 0, 0)
            )

            text_rect = text.get_rect(
                center=(400, 300)
            )

            self.screen.blit(
                text,
                text_rect
            )