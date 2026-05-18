import pygame
import random

from boss_fire import BossFire
from boss_bullet import BossBullet
from boss_plasma import BossPlasma

class BossEnemy(pygame.sprite.Sprite):

    def __init__(self, screen, level):

        super().__init__()

        self.screen = screen
        # ⚡ plasma group
        self.plasma_group = pygame.sprite.Group()
        # ⏱ plasma timer
        self.last_plasma = pygame.time.get_ticks()
        self.plasma_delay = 5000
        # 👑 BOSS IMAGE
        # 👑 LEVEL BASED BOSS IMAGE
        boss_images = {
                       1: "boss1.png",
                       2: "boss2.png",
                       3: "boss3.png",
                       4: "boss4.png",
                       5: "boss5.png"
                    }
        boss_image = boss_images.get(level,"boss5.png")
        self.image = pygame.image.load(boss_image).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (140, 100)
        )

        # 👑 START FROM TOP
        self.rect = self.image.get_rect(
            center=(400, -120)
        )

        # ❤️ HEALTH
        self.max_health = 20 + (level * 10)

        self.health = self.max_health

        # =====================================
        # 🚀 MOVEMENT SYSTEM
        # =====================================

        # 🎯 float position
        self.pos_x = float(self.rect.x)
        self.pos_y = float(self.rect.y)

        # 🚀 speed
        self.speed_x = 3
        self.speed_y = 2

        # 🎲 random movement timer
        self.move_timer = pygame.time.get_ticks()

        self.move_delay = 3000

        # =====================================
        # 🔥 FIRE SYSTEM
        # =====================================

        self.fire_group = pygame.sprite.Group()

        self.last_fire = pygame.time.get_ticks()

        self.fire_delay = 3500

        # =====================================
        # 🔫 BULLET SYSTEM
        # =====================================

        self.bullet_group = pygame.sprite.Group()

        self.last_bullet = pygame.time.get_ticks()

        self.bullet_delay = 1800

    # =====================================
    # 🔥 FIRE ATTACK
    # =====================================
    def shoot(self, player):

        current_time = pygame.time.get_ticks()

        if (
            current_time - self.last_fire
            > self.fire_delay
        ):

            dx = (
                player.rect.centerx
                - self.rect.centerx
            )

            dy = (
                player.rect.centery
                - self.rect.centery
            )

            # 📏 normalize direction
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

            # 🔥 limit fires
            if len(self.fire_group) < 12:

                self.fire_group.add(fire)

            self.last_fire = current_time

    # =====================================
    # 🔫 BULLET ATTACK
    # =====================================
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

            # 🔫 limit bullets
            if len(self.bullet_group) < 20:

                self.bullet_group.add(
                    bullet1,
                    bullet2
                )

            self.last_bullet = current_time

    # =====================================
    # 🧠 AI MOVEMENT
    # =====================================
    def move_ai(self):

        current_time = pygame.time.get_ticks()

        # 🎲 random direction
        if (
            current_time - self.move_timer
            > self.move_delay
        ):

            self.speed_x = random.choice(
                [-3, -2, 2, 3]
            )

            self.speed_y = random.choice(
                [-2, -1, 1, 2]
            )

            self.move_timer = current_time

        # 🚀 smooth movement
        self.pos_x += self.speed_x
        self.pos_y += self.speed_y

        self.rect.x = int(self.pos_x)
        self.rect.y = int(self.pos_y)

        # ↔ LEFT-RIGHT LIMIT
        if self.rect.left <= 0:

            self.rect.left = 0

            self.pos_x = self.rect.x

            self.speed_x *= -1

        elif self.rect.right >= 800:

            self.rect.right = 800

            self.pos_x = self.rect.x

            self.speed_x *= -1

        # ↕ UP-DOWN LIMIT
        if self.rect.top <= 30:

            self.rect.top = 30

            self.pos_y = self.rect.y

            self.speed_y *= -1

        elif self.rect.bottom >= 250:

            self.rect.bottom = 250

            self.pos_y = self.rect.y

            self.speed_y *= -1

    # =====================================
    # 🎮 UPDATE
    # =====================================
    def update(self, player):

        # 👑 ENTRY ANIMATION
        if self.rect.y < 80:

            self.rect.y += 2

            self.pos_y = self.rect.y

        else:

            # 🧠 movement
            self.move_ai()

            # 🔫 bullets
            self.normal_shoot()

            # 🔥 fire
            self.shoot(player)
            # ⚡ plasma
            self.plasma_attack()
        
        # 🔄 update attacks
        self.bullet_group.update()
        self.plasma_group.update()
        self.fire_group.update()

    # 💥 DAMAGE
    def take_damage(self, amount):

        self.health -= amount

    # ⚡ PLASMA ATTACK
    def plasma_attack(self):
        current_time = pygame.time.get_ticks()
        if (
        current_time - self.last_plasma
        > self.plasma_delay
        ):
            plasma = BossPlasma(
            self.rect.centerx,
            self.rect.bottom
            )

            # ⚡ limit plasma
            if len(self.plasma_group) < 5:
               self.plasma_group.add(plasma)
               self.last_plasma = current_time

    # 🎨 DRAW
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

        # 🔥 fire
        self.fire_group.draw(
            self.screen
        )
        # ⚡ plasma
        self.plasma_group.draw(
            self.screen
        )

        # ❤️ HEALTH BAR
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

        # 🟢 health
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