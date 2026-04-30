import pygame
import random
from config import *
from button import Button
from player import Player
from enemy import Enemy
from utils import draw_gradient_bg

def game(screen):
    # Create player and enemy
    player = Player(180, 480)
    enemy = Enemy(720, 480)
    
    # Game variables
    score = 0
    timer = 10
    question_num = 0
    
    # Mix all questions together
    all_questions = questions['easy'][:5] + questions['medium'][:5] + questions['hard'][:5]
    random.shuffle(all_questions)
    
    # Get first question
    current_q = all_questions[question_num]
    
    # Time tracking
    clock = pygame.time.Clock()
    last_time = pygame.time.get_ticks()
    
    # Feedback variables
    answer_feedback = None
    feedback_time = 0
    
    while True:
        current_time = pygame.time.get_ticks()
        
        # Count down timer (only when not showing feedback)
        if answer_feedback is None:
            if current_time - last_time >= 1000:
                timer -= 1
                last_time = current_time
        
        # Check if time ran out
        if timer <= 0 and answer_feedback is None:
            answer_feedback = "timeout"
            feedback_time = current_time
            enemy.attack()
            
            # Deduct score based on difficulty
            if question_num < 5:
                score -= 5
                timer = 5
            elif question_num < 10:
                score -= 10
                timer = 5
            else:
                score -= 25
                timer = 5
        
        # Draw everything
        draw_gradient_bg(screen)
        
        # Draw question box at top
        pygame.draw.rect(screen, WHITE, (50, 30, 220, 80), border_radius=10)
        pygame.draw.rect(screen, BLACK, (50, 30, 220, 80), 3, border_radius=10)
        q_text = font.render("QUESTIONS", True, BLACK)
        screen.blit(q_text, (75, 55))
        
        # Draw score box
        pygame.draw.rect(screen, WHITE, (730, 30, 80, 50), border_radius=10)
        pygame.draw.rect(screen, BLACK, (730, 30, 80, 50), 3, border_radius=10)
        score_label = tiny_font.render("Score", True, DARK_GRAY)
        screen.blit(score_label, (740, 35))
        score_text = small_font.render(str(score), True, BLACK)
        screen.blit(score_text, (score_text.get_rect(center=(770, 65))))
        
        # Draw timer circle (red if low time)
        timer_color = RED if timer <= 3 else BLUE
        pygame.draw.circle(screen, WHITE, (840, 55), 30)
        pygame.draw.circle(screen, timer_color, (840, 55), 30, 4)
        timer_text = small_font.render(f"{timer}s", True, timer_color)
        screen.blit(timer_text, (timer_text.get_rect(center=(840, 55))))
        
        # Draw question text box
        question_box = pygame.Rect(50, 130, 800, 80)
        pygame.draw.rect(screen, WHITE, question_box, border_radius=10)
        pygame.draw.rect(screen, BLACK, question_box, 3, border_radius=10)
        
        # Wrap question text if too long
        words = current_q['q'].split()
        lines = []
        current_line = []
        for word in words:
            test_line = ' '.join(current_line + [word])
            if tiny_font.size(test_line)[0] < 760:
                current_line.append(word)
            else:
                lines.append(' '.join(current_line))
                current_line = [word]
        lines.append(' '.join(current_line))
        
        # Draw each line of question
        y_offset = 145 + (80 - len(lines) * 25) // 2
        for line in lines:
            question_text = tiny_font.render(line, True, BLACK)
            screen.blit(question_text, (60, y_offset))
            y_offset += 25
        
        # Draw option buttons
        option_btns = []
        for i in range(4):
            btn = Button(50, 230 + i * 70, 800, 55, current_q['options'][i], BLUE)
            mouse_pos = pygame.mouse.get_pos()
            btn.update(mouse_pos)
            btn.draw(screen)
            option_btns.append(btn)
        
        # Update and draw characters
        player.update()
        enemy.update()
        player.draw(screen)
        enemy.draw(screen)
        
        # Show feedback message if answer was given
        if answer_feedback:
            if answer_feedback == "correct":
                feedback_text = font.render("Correct! Player Attacks!", True, GREEN)
            elif answer_feedback == "wrong":
                feedback_text = font.render("Wrong! Enemy Attacks!", True, RED)
            else:
                feedback_text = font.render("Time Out! Enemy Attacks!", True, RED)
            
            # Draw feedback with background
            text_rect = feedback_text.get_rect(center=(WIDTH // 2, 560))
            pygame.draw.rect(screen, WHITE, text_rect.inflate(20, 10), border_radius=8)
            screen.blit(feedback_text, text_rect)
            
            # Move to next question after 2 seconds
            if current_time - feedback_time > 2000:
                answer_feedback = None
                question_num += 1
                
                # Check if game is over
                if question_num >= 15:
                    return score  # Return final score
                
                # Load next question
                current_q = all_questions[question_num]
                last_time = pygame.time.get_ticks()
        
        # Handle events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return score
            
            # Check if option was clicked
            if event.type == pygame.MOUSEBUTTONDOWN and answer_feedback is None:
                pos = pygame.mouse.get_pos()
                for i, btn in enumerate(option_btns):
                    if btn.clicked(pos):
                        # Check if answer is correct
                        if i == current_q['ans']:
                            answer_feedback = "correct"
                            player.attack()
                            enemy.get_hit()
                            
                            # Add score and time based on difficulty
                            if question_num < 5:
                                score += 10
                                timer += 10
                            elif question_num < 10:
                                score += 20
                                timer += 20
                            else:
                                score += 50
                                timer += 50
                        else:
                            answer_feedback = "wrong"
                            enemy.attack()
                            
                            # Deduct score and time based on difficulty
                            if question_num < 5:
                                score -= 5
                                timer -= 5
                            elif question_num < 10:
                                score -= 10
                                timer -= 10
                            else:
                                score -= 25
                                timer -= 25
                            
                            # Keep minimum 5 seconds
                            timer = max(5, timer)
                        
                        feedback_time = current_time
        
        pygame.display.flip()
        clock.tick(60)
