import pygame
import sys
from config import *
from enemy import Enemy

pygame.init()

# Create screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Enemy Test")

clock = pygame.time.Clock()

# Create enemy
enemy = Enemy(500, 400)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # Press SPACE to trigger attack
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                enemy.attack()
            
            # Press H to simulate hit
            if event.key == pygame.K_h:
                enemy.get_hit()

    screen.fill(WHITE)

    # Update and draw enemy
    enemy.update()
    enemy.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()