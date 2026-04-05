# Snake Game

A classic Snake game implementation using Python and Pygame.

## Features

- Classic snake gameplay with arrow key controls
- Score tracking and snake length display
- Progressive speed increase as you eat more food
- Pause/resume functionality
- Game over screen with restart option
- Clean, colorful graphics with grid background

## Installation

1. Ensure you have Python 3.6+ installed
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## How to Play

1. Run the game:
   ```bash
   python main.py
   ```

2. **Controls:**
   - **Arrow Keys**: Move the snake
   - **SPACE**: Pause/Resume the game
   - **R**: Restart the game (when paused or game over)
   - **Q**: Quit the game (when game over)

3. **Objective:**
   - Eat the red food to grow your snake and increase your score
   - Avoid hitting the walls or yourself
   - Try to achieve the highest score possible!

## Game Rules

- The snake moves continuously in the current direction
- Eating food makes the snake grow longer
- The game ends if the snake hits a wall or itself
- Each food eaten increases your score by 10 points
- The game speed gradually increases as you eat more food

## File Structure

- `main.py` - Game entry point
- `snake_game.py` - Main game engine with game loop and rendering
- `snake.py` - Snake class with movement and collision logic
- `food.py` - Food class with placement and collision detection
- `config.py` - Game configuration and constants
- `test_game.py` - Unit tests for game logic
- `requirements.txt` - Python dependencies

## Technical Details

- **Screen Size**: 800x600 pixels
- **Grid Size**: 20x20 pixels per cell
- **Initial Speed**: 10 FPS
- **Speed Increase**: +0.5 FPS per food eaten (max 20 FPS)
- **Starting Snake Length**: 3 segments

## Testing

Run the unit tests to verify game logic:
```bash
python test_game.py
```

## Requirements

- Python 3.6+
- Pygame 2.5.2