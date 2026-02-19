import pygame

class Explosion:
    def __init__(self, x, y, max_radius=30):
        self.x = x
        self.y = y
        self.radius = 5
        self.max_radius = max_radius
        self.active = True

    def update(self):
        self.radius += 2
        if self.radius >= self.max_radius:
            self.active = False

    def draw(self, screen):
        if self.active:
            pygame.draw.circle(screen, (255, 165, 0), (self.x, self.y), self.radius)
