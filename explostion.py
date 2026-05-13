import pygame

class Explosion(pygame.sprite.Sprite):
    def __init__(self, center):
        super().__init__()
        self.images = []
        
        for size in range(10, 50, 10):
            img = pygame.Surface((size, size), pygame.SRCALPHA)
            pygame.draw.circle(img, (255, 100, 0), (size//2, size//2), size//2)
            self.images.append(img)

        self.index = 0
        self.image = self.images[self.index]
        self.rect = self.image.get_rect(center=center)
        self.counter = 0

    def update(self):
        self.counter += 1
        if self.counter >= 5:
            self.counter = 0
            self.index += 1

            if self.index >= len(self.images):
                self.kill()
            else:
                center = self.rect.center
                self.image = self.images[self.index]
                self.rect = self.image.get_rect(center=center)