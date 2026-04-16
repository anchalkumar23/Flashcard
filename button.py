import pygame
from config import *

class Button:
    def __init__(self, x, y, w, h, text, color=BLUE):
        # Position and size of button
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color
        self.hover = False  # Is mouse hovering over button?
        
    def draw(self, surface):
        # Change color when mouse hovers
        col = LIGHT_BLUE if self.hover else self.color
        
        # Draw filled rounded rectangle
        pygame.draw.rect(surface, col, self.rect, border_radius=10)
        # Draw border
        pygame.draw.rect(surface, BLACK, self.rect, 3, border_radius=10)
        
        # Draw text in center
        text_surf = font.render(self.text, True, WHITE)
        text_rect = text_surf.get_rect(center=self.rect.center)
        surface.blit(text_surf, text_rect)
        
    def update(self, pos):
        # Check if mouse is ojopver button
        self.hover = self.rect.collidepoint(pos)
        
    def clicked(self, pos):
        # Check if button was clicked
        return self.rect.collidepoint(pos)
