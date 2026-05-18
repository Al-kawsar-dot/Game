import pygame


class PlasmaBall(pygame.sprite.Sprite):

    def __init__(self, screen, enemy):

        super().__init__()

        self.screen = screen

        # 🔵 plasma image
        self.image = pygame.image.load(
            "plasma1.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image,
            (30, 30)
        )

        self.rect = self.image.get_rect(
            center=enemy.rect.center
        )

        # 🚀 movement
        self.speed = 4

    def update(self):

        self.rect.y += self.speed

        # ❌ remove
        if self.rect.top > 650:

            self.kill()