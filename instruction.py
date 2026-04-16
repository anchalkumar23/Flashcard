import pygame
from config import *
from button import Button
from utils import draw_gradient_bg

def instruction_page(screen):
    back_btn = Button(325, 520, 250, 60, "BACK", GREEN)
    
    while True:
        draw_gradient_bg(screen)
        
        # Draw title
        title = header_font.render("Instructions", True, BLUE)
        screen.blit(title, (title.get_rect(center=(WIDTH // 2, 60))))
        
        # List of instructions
        instructions = [
            "• Python questions across three difficulty levels",
            "• Easy, Medium, and Hard - 5 questions each",
            "• Answer correctly - Player attacks Enemy",
            "• Wrong answer or timeout - Enemy attacks Player",
            "",
            "Score Changes:",
            "Easy: +10 correct / -5 wrong",
            "Medium: +20 correct / -10 wrong",
            "Hard: +50 correct / -25 wrong"
        ]
        
        # Draw each instruction line
        y = 130
        for inst in instructions:
            if inst == "":
                y += 15
                continue
            text = tiny_font.render(inst, True, BLACK)
            screen.blit(text, (180, y))
            y += 35
        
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
