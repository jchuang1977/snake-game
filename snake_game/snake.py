"""
Snake class for the Snake Game
"""

from config import *

class Snake:
    def __init__(self):
        """Initialize the snake with starting position and direction"""
        self.reset()

    def reset(self):
        """Reset snake to initial state"""
        # Start in the middle of the screen
        start_x = GRID_WIDTH // 2
        start_y = GRID_HEIGHT // 2

        # Initial snake body (3 segments)
        self.body = [
            (start_x, start_y),
            (start_x - 1, start_y),
            (start_x - 2, start_y)
        ]

        self.direction = RIGHT
        self.next_direction = RIGHT
        self.grow_pending = 0

    def change_direction(self, new_direction):
        """Change snake direction (prevent reverse direction)"""
        # Prevent moving in opposite direction
        if (new_direction[0] * -1, new_direction[1] * -1) != self.direction:
            self.next_direction = new_direction

    def move(self):
        """Move the snake one step forward"""
        self.direction = self.next_direction

        # Get head position
        head_x, head_y = self.body[0]

        # Calculate new head position
        dir_x, dir_y = self.direction
        new_head = (head_x + dir_x, head_y + dir_y)

        # Add new head
        self.body.insert(0, new_head)

        # Remove tail if not growing
        if self.grow_pending > 0:
            self.grow_pending -= 1
        else:
            self.body.pop()

    def grow(self):
        """Make the snake grow by one segment"""
        self.grow_pending += 1

    def check_collision(self):
        """Check for collisions with walls or self"""
        head = self.body[0]

        # Check wall collision
        if (head[0] < 0 or head[0] >= GRID_WIDTH or
            head[1] < 0 or head[1] >= GRID_HEIGHT):
            return True

        # Check self collision
        if head in self.body[1:]:
            return True

        return False

    def get_head(self):
        """Get the position of snake head"""
        return self.body[0]

    def get_body(self):
        """Get the complete snake body"""
        return self.body

    def get_length(self):
        """Get the length of the snake"""
        return len(self.body)