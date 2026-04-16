import pygame
import random
from config import *

class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.attacking = False  # Is enemy attacking?
        self.attack_frame = 0  # Attack animation frame
        self.hit = False  # Was enemy just hit?
        self.hit_frame = 0  # Hit animation frame
        
    def draw(self, surface):
        offset = 0
        # Move enemy forward (left) during attack
        if self.attacking:
            offset = -min(self.attack_frame * 10, 80)
        
        # Shake when hit
        shake_x = 0
        shake_y = 0
        if self.hit:
            shake_x = random.randint(-5, 5)
            shake_y = random.randint(-5, 5)
            
        x = self.x + offset + shake_x
        y = self.y + shake_y
        
        # Draw head
        pygame.draw.circle(surface, RED, (x, y - 40), 18)
        
        # Draw body
        pygame.draw.line(surface, RED, (x, y - 22), (x, y + 15), 4)
        
        # Draw arms - extended during attack
        if self.attacking and self.attack_frame < 8:
            pygame.draw.line(surface, RED, (x, y - 10), (x - 25, y - 10), 4)
            pygame.draw.line(surface, RED, (x, y), (x - 15, y + 10), 4)
        else:
            pygame.draw.line(surface, RED, (x, y - 10), (x - 20, y + 5), 4)
            pygame.draw.line(surface, RED, (x, y - 10), (x + 20, y + 5), 4)
            
        # Draw legs
        pygame.draw.line(surface, RED, (x, y + 15), (x - 15, y + 45), 4)
        pygame.draw.line(surface, RED, (x, y + 15), (x + 15, y + 45), 4)
        
        # Draw label
        text = small_font.render("Enemy", True, RED)
        surface.blit(text, (self.x - 30, self.y + 50))
        
    def attack(self):
        # Start attack animation
        self.attacking = True
        self.attack_frame = 0
        
    def get_hit(self):
        # Start hit animation
        self.hit = True
        self.hit_frame = 0
        
    def update(self):
        # Update attack animation
        if self.attacking:
            self.attack_frame += 1
            if self.attack_frame > 15:
                self.attacking = False
                self.attack_frame = 0
        
        # Update hit animation
        if self.hit:
            self.hit_frame += 1
            if self.hit_frame > 10:
                self.hit = False
                self.hit_frame = 0
