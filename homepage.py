import pygame
from config import *
from button import Button
from utils import draw_gradient_bg

def home_page(screen):
    # Create all the buttons
    start_btn = Button(325, 200, 250, 60, "START")
    inst_btn = Button(325, 280, 250, 60, "INSTRUCTION")
    score_btn = Button(325, 360, 250, 60, "All Time Score")
    end_btn = Button(325, 440, 250, 60, "EXIT", RED)
    
    buttons = [start_btn, inst_btn, score_btn, end_btn]
    
    while True:
        # Draw background
        draw_gradient_bg(screen)
        
        # Draw title with shadow effect
        title = header_font.render("PyMaster", True, BLUE)
        title_rect = title.get_rect(center=(WIDTH // 2, 100))
        shadow = header_font.render("PyMaster", True, DARK_GRAY)
        screen.blit(shadow, (title_rect.x + 3, title_rect.y + 3))
        screen.blit(title, title_rect)
        
        # Draw subtitle
        subtitle = small_font.render("Python Quiz Combat Game", True, DARK_GRAY)
        screen.blit(subtitle, (subtitle.get_rect(center=(WIDTH // 2, 150))))
        
        # Update and draw all buttons
        mouse_pos = pygame.mouse.get_pos()
        for btn in buttons:
            btn.update(mouse_pos)
            btn.draw(screen)
        
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_btn.clicked(mouse_pos):
                    return "start"
                if inst_btn.clicked(mouse_pos):
                    return "instruction"
                if score_btn.clicked(mouse_pos):
                    return "score"
                if end_btn.clicked(mouse_pos):
                    return "quit"
                    
        pygame.display.flip()
