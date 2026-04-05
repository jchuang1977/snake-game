"""
Food class for the Snake Game
"""

import random
from config import *

class Food:
    def __init__(self):
        """Initialize food with random position"""
        self.position = self._generate_random_position()

    def _generate_random_position(self, snake_body=None):
        """Generate a random position for food, avoiding snake body"""
        if snake_body is None:
            snake_body = []

        while True:
            position = (
                random.randint(0, GRID_WIDTH - 1),
                random.randint(0, GRID_HEIGHT - 1)
            )

            # Make sure food doesn't appear on snake
            if position not in snake_body:
                return position

    def respawn(self, snake_body):
        """Generate new food position avoiding snake"""
        self.position = self._generate_random_position(snake_body)

    def get_position(self):
        """Get current food position"""
        return self.position

    def check_collision(self, snake_head):
        """Check if snake head collides with food"""
        return snake_head == self.position