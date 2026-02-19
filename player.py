import pygame
from bullet import Bullet

class Player:
    def __init__(self, x, y):
        self.image = pygame.image.load("assets/rocket.png")
        self.image = pygame.transform.scale(self.image, (80, 80))  # Resize if needed
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 5
        self.bullets = []

    def handle_movement(self, keys, screen_width, screen_height):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] and self.rect.right < screen_width:
            self.rect.x += self.speed
        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.bottom < screen_height:
            self.rect.y += self.speed

   
    def draw(self, screen):
        screen.blit(self.image, self.rect)


    def shoot(self):
        # Bullet moves upward
        bullet_x = self.rect.centerx
        bullet_y = self.rect.top
        self.bullets.append(Bullet(bullet_x, bullet_y, -10))

    def update_bullets(self, screen):
        for bullet in self.bullets:
            bullet.update()
            bullet.draw(screen)

        self.bullets = [b for b in self.bullets if b.rect.bottom > 0]    
