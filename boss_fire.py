import pygame


class BossFire(pygame.sprite.Sprite):

    def __init__(self, x, y, dx, dy):

        super().__init__()

        # 🔥 image
        self.image = pygame.image.load(
            "thumb.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (35, 35)
        )

        self.rect = self.image.get_rect(
            center=(x, y)
        )

        # 🎯 float position
        self.pos_x = float(self.rect.x)
        self.pos_y = float(self.rect.y)

        # 🚀 normalized direction
        self.vel_x = dx * 8
        self.vel_y = dy * 8

        # 🌍 gravity
        self.gravity = 0.15

    def update(self):

        # 🌍 smooth gravity
        self.vel_y += self.gravity

        # 🚀 movement
        self.pos_x += self.vel_x
        self.pos_y += self.vel_y

        # apply to rect
        self.rect.x = int(self.pos_x)
        self.rect.y = int(self.pos_y)

        # ❌ remove offscreen
        if (
            self.rect.top > 700
            or self.rect.bottom < -100
            or self.rect.left < -100
            or self.rect.right > 900
        ):

            self.kill()