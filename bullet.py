import pygame

class Bullet:
    def __init__(self, x, y, speed):
        self.rect = pygame.Rect(x-5, y-5, 10, 10)
        self.color = (255, 255, 0)
        self.speed = speed

    def update(self):
        self.rect.y += self.speed

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.rect.center, 5)
