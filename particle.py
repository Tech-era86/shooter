import pygame
import random

class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = random.randint(4, 6)
        self.color = (255, 255, 0)
        self.speed_x = random.uniform(-2, 2)
        self.speed_y = random.uniform(-2, 0)
        self.lifetime = 20

    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.lifetime -= 1

    def draw(self, screen):
        if self.lifetime > 0:
            pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.radius)
