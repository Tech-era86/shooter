import pygame
import random
from player import Player
from enemy import Enemy
from bullet import Bullet
from explosion import Explosion
from particle import Particle

# Initialize Pygame
pygame.init()
Width,Height = 800, 600

background = pygame.image.load("assets/space.png")
background = pygame.transform.scale(background, (Width, Height))
screen = pygame.display.set_mode((Width, Height))
pygame.display.set_caption("Space Shooter")
clock = pygame.time.Clock()

# Game Objects
player = Player(Width//2, Height-60)
enemies = []
explosions = []
particles = []

 
score=0
font = pygame.font.SysFont(None, 36)

# Enemy spawn event
ENEMY_SPAWN_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(ENEMY_SPAWN_EVENT, 1500)

running = True
while running:
    clock.tick(60)
    screen.blit(background, (0, 0))
    

    # Event handling
    for event in pygame.event.get( ):
        if event.type == pygame.QUIT:
            running = False

            #enemy spawn event
        if event.type == ENEMY_SPAWN_EVENT:
            x = random.randint(0, Width-40)
            enemies.append(Enemy(x, 0))
            
    
            #for shooting
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                player.shoot()

    keys = pygame.key.get_pressed() #keys for movement
    player.handle_movement(keys, Width, Height)

    # Update bullets
    for bullet in player.bullets[:]:
        bullet.update()
        particles.append(Particle(bullet.rect.centerx, bullet.rect.centery))
        if bullet.rect.bottom < 0:
            player.bullets.remove(bullet)

    # Update enemies
    for enemy in enemies[:]:
        enemy.speed = 1.5 + score * 0.05
        enemy.move_towards_player(player)

        # Collision with bullets
        for bullet in player.bullets[:]:
            if enemy.rect.colliderect(bullet.rect):
                player.bullets.remove(bullet)
                enemies.remove(enemy)
                explosions.append(Explosion(enemy.rect.centerx, enemy.rect.centery))
                score += 1
                break
        # Collision with player
        if enemy.rect.colliderect(player.rect):
            print("Game Over")
            running = False

    # Update explosions
    for explosion in explosions[:]:
        explosion.update()
        if not explosion.active:
            explosions.remove(explosion)

    # Update particles
    for particle in particles[:]:
        particle.update()
        if particle.lifetime <= 0:
            particles.remove(particle)

    # Draw objects
    player.draw(screen)
    for bullet in player.bullets:
        bullet.draw(screen)
    for enemy in enemies:
        enemy.draw(screen)
    for explosion in explosions:
        explosion.draw(screen)
    for particle in particles:
        particle.draw(screen)
    
      # Draw score
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

   

    pygame.display.update()

pygame.quit()


