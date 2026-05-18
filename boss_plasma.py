import pygame


class BossPlasma(pygame.sprite.Sprite):

    def __init__(self, x, y):

        super().__init__()

        # ⚡ plasma image
        self.image = pygame.image.load(
            "plasma3.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (45, 45)
        )

        self.rect = self.image.get_rect(
            center=(x, y)
        )

        # 🚀 movement
        self.speed = 5

    def update(self):

        self.rect.y += self.speed

        # ❌ remove
        if self.rect.top > 700:

            self.kill()