import pygame
import math

class Enemy:
    def __init__(self, x, y, speed=1.5):
        self.image = pygame.image.load("assets/asteroid.png")
        self.image = pygame.transform.scale(self.image, (40, 40))  # Resize if needed
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = speed

    def move_towards_player(self, player):
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        distance = math.hypot(dx, dy)
        if distance == 0:
            distance = 1
        dx /= distance
        dy /= distance
        self.rect.x += dx* self.speed
        self.rect.y += dy* self.speed

    def draw(self, screen):
        screen.blit(self.image, self.rect)
   
