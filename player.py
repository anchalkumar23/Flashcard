import pygame
from config import *

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.attacking = False  # Is player currently attacking?
        self.attack_frame = 0  # Which frame of attack animation
        
    def draw(self, surface):
        offset = 0
        # Move player forward during attack
        if self.attacking:
            offset = min(self.attack_frame * 10, 80)
            
        x = self.x + offset
        
        # Draw head (circle)
        pygame.draw.circle(surface, BLACK, (x, self.y - 40), 18)
        
        # Draw body (vertical line)
        pygame.draw.line(surface, BLACK, (x, self.y - 22), (x, self.y + 15), 4)
        
        # Draw arms - change position during attack
        if self.attacking and self.attack_frame < 8:
            # Arms extended forward when attacking
            pygame.draw.line(surface, BLACK, (x, self.y - 10), (x + 25, self.y - 10), 4)
            pygame.draw.line(surface, BLACK, (x, self.y), (x + 15, self.y + 10), 4)
        else:
            # Normal arms position
            pygame.draw.line(surface, BLACK, (x, self.y - 10), (x - 20, self.y + 5), 4)
            pygame.draw.line(surface, BLACK, (x, self.y - 10), (x + 20, self.y + 5), 4)
            
        # Draw legs
        pygame.draw.line(surface, BLACK, (x, self.y + 15), (x - 15, self.y + 45), 4)
        pygame.draw.line(surface, BLACK, (x, self.y + 15), (x + 15, self.y + 45), 4)
        
        # Draw label
        text = small_font.render("Player", True, BLACK)
        surface.blit(text, (self.x - 30, self.y + 50))
        
    def attack(self):
        # Start attack animation
        self.attacking = True
        self.attack_frame = 0
        
    def update(self):
        # Update animation frame
        if self.attacking:
            self.attack_frame += 1
            # End attack after 15 frames
            if self.attack_frame > 15:
                self.attacking = False
                self.attack_frame = 0
