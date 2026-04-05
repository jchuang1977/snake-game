"""
Main entry point for Snake Game
"""

from snake_game import SnakeGame

def main():
    """Main function to run the Snake game"""
    print("Starting Snake Game...")
    print("Controls:")
    print("- Arrow keys: Move snake")
    print("- SPACE: Pause/Resume")
    print("- R: Restart (when paused or game over)")
    print("- Q: Quit (when game over)")
    print()

    game = SnakeGame()
    game.run()

if __name__ == "__main__":
    main()