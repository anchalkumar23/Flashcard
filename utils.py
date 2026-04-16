import pygame
from config import *

def draw_gradient_bg(surface):
    # Draw a nice gradient background from light to darker blue
    for i in range(HEIGHT):
        color = (230 - i // 10, 240 - i // 15, 255)
        pygame.draw.line(surface, color, (0, i), (WIDTH, i))