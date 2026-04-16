import pygame

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 900
HEIGHT = 650

# Colors we use throughout the game
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (50, 120, 200)
LIGHT_BLUE = (150, 200, 255)
GRAY = (220, 220, 220)
DARK_GRAY = (100, 100, 100)
YELLOW = (255, 215, 0)

# Fonts for different text sizes
font = pygame.font.Font(None, 40)
small_font = pygame.font.Font(None, 30)
tiny_font = pygame.font.Font(None, 24)
header_font = pygame.font.Font(None, 50)

# All the questions divided by difficulty
questions = {
    'easy': [
        {"q": "What is the output of bool([])?", "options": ["True", "False", "None", "Error"], "ans": 1},
        {"q": "Which keyword defines a function?", "options": ["def", "func", "define", "function"], "ans": 0},
        {"q": "Which data type is mutable?", "options": ["tuple", "list", "string", "int"], "ans": 1},
        {"q": "What is the output of print(2 ** 3)?", "options": ["6", "8", "9", "5"], "ans": 1},
        {"q": "Which symbol is used for comments?", "options": ["//", "#", "/*", "--"], "ans": 1}
    ],
    'medium': [
        {"q": "Which method adds element to list?", "options": ["add()", "append()", "insert()", "push()"], "ans": 1},
        {"q": "What does len() return?", "options": ["size", "length", "count", "items"], "ans": 1},
        {"q": "Which is used for exception handling?", "options": ["catch", "try", "handle", "error"], "ans": 1},
        {"q": "What does 'self' represent?", "options": ["class", "object", "instance", "method"], "ans": 2},
        {"q": "Which operator checks identity?", "options": ["==", "is", "===", "eq"], "ans": 1}
    ],
    'hard': [
        {"q": "What is a decorator in Python?", "options": ["function modifier", "class wrapper", "callable object", "all above"], "ans": 3},
        {"q": "Which is NOT valid lambda?", "options": ["lambda x: x+1", "lambda: 5", "lambda x,y: x*y", "lambda return x"], "ans": 3},
        {"q": "What does __init__ do?", "options": ["creates class", "initializes object", "destroys object", "none"], "ans": 1},
        {"q": "Which creates shallow copy?", "options": ["copy()", "deepcopy()", "clone()", "duplicate()"], "ans": 0},
        {"q": "What is GIL in Python?", "options": ["Global Import Lock", "Global Interpreter Lock", "General Interface", "none"], "ans": 1}
    ]
}