import pygame
from config import *
from button import Button
from utils import draw_gradient_bg

def score_page(screen, all_time_score):
    back_btn = Button(325, 400, 250, 60, "BACK", GREEN)
    
    while True:
        draw_gradient_bg(screen)
        
        # Draw title
        title = header_font.render("All Time Score", True, BLUE)
        screen.blit(title, (title.get_rect(center=(WIDTH // 2, 150))))
        
        # Draw the score in big yellow text
        score_text = header_font.render(str(all_time_score), True, YELLOW)
        screen.blit(score_text, (score_text.get_rect(center=(WIDTH // 2, 250))))
        
        # Update and draw back button
        mouse_pos = pygame.mouse.get_pos()
        back_btn.update(mouse_pos)
        back_btn.draw(screen)
        
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.MOUSEBUTTONDOWN:
                if back_btn.clicked(mouse_pos):
                    return "home"
                    
        pygame.display.flip()
