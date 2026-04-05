"""
Game configuration and constants for Snake Game
"""

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

# Colors (RGB)
BACKGROUND_COLOR = (16, 78, 139)  # Dark blue
SNAKE_COLOR = (50, 205, 50)       # Lime green
FOOD_COLOR = (220, 20, 60)        # Crimson
TEXT_COLOR = (255, 255, 255)      # White
GRID_COLOR = (25, 25, 112)        # Midnight blue

# Game settings
INITIAL_SPEED = 10
SPEED_INCREMENT = 0.5
MAX_SPEED = 20

# Direction constants
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

# Game states
STATE_PLAYING = "playing"
STATE_GAME_OVER = "game_over"
STATE_PAUSED = "paused"