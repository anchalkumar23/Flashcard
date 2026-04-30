import pygame
import sys
from config import *
from homepage import home_page
from instruction import instruction_page
from scorepage import score_page
from game import game

def main():
    # Create the game window
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("PyMaster")
    
    # Track score across multiple games
    try:
        with open("score.txt", "r") as f:
            all_time_score = int(f.read())
    except:
        all_time_score = 0
    
    # Main game loop
    while True:
        # Show home page
        result = home_page(screen)
        
        if result == "quit":
            break
        elif result == "start":
            # Start game and get final score
            final_score = game(screen)
            all_time_score += final_score
            with open("score.txt", "w") as f:
                f.write(str(all_time_score))
        elif result == "instruction":
            result = instruction_page(screen)
            if result == "quit":
                break
        elif result == "score":
            result = score_page(screen, all_time_score)
            if result == "quit":
                break
    
    # Quit pygame
    pygame.quit()
    sys.exit()

# Run the game
if __name__ == "__main__":
    main()