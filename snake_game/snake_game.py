"""
Main Snake Game engine
"""

import pygame
import sys
from config import *
from snake import Snake
from food import Food

class SnakeGame:
    def __init__(self):
        """Initialize the game"""
        pygame.init()
        pygame.display.set_caption("Snake Game")

        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 36)

        self.reset_game()

    def reset_game(self):
        """Reset game to initial state"""
        self.snake = Snake()
        self.food = Food()
        self.score = 0
        self.game_state = STATE_PLAYING
        self.speed = INITIAL_SPEED

    def handle_events(self):
        """Handle user input events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if self.game_state == STATE_PLAYING:
                    if event.key == pygame.K_UP:
                        self.snake.change_direction(UP)
                    elif event.key == pygame.K_DOWN:
                        self.snake.change_direction(DOWN)
                    elif event.key == pygame.K_LEFT:
                        self.snake.change_direction(LEFT)
                    elif event.key == pygame.K_RIGHT:
                        self.snake.change_direction(RIGHT)
                    elif event.key == pygame.K_SPACE:
                        self.game_state = STATE_PAUSED

                elif self.game_state == STATE_PAUSED:
                    if event.key == pygame.K_SPACE:
                        self.game_state = STATE_PLAYING
                    elif event.key == pygame.K_r:
                        self.reset_game()

                elif self.game_state == STATE_GAME_OVER:
                    if event.key == pygame.K_r:
                        self.reset_game()
                    elif event.key == pygame.K_q:
                        return False

        return True

    def update(self):
        """Update game state"""
        if self.game_state != STATE_PLAYING:
            return

        # Move snake
        self.snake.move()

        # Check collisions
        if self.snake.check_collision():
            self.game_state = STATE_GAME_OVER
            return

        # Check food collision
        if self.food.check_collision(self.snake.get_head()):
            self.snake.grow()
            self.food.respawn(self.snake.get_body())
            self.score += 10

            # Increase speed slightly
            self.speed = min(self.speed + SPEED_INCREMENT, MAX_SPEED)

    def draw(self):
        """Draw game elements"""
        self.screen.fill(BACKGROUND_COLOR)

        # Draw grid
        self._draw_grid()

        # Draw snake
        self._draw_snake()

        # Draw food
        self._draw_food()

        # Draw score
        self._draw_score()

        # Draw game state messages
        if self.game_state == STATE_PAUSED:
            self._draw_paused_message()
        elif self.game_state == STATE_GAME_OVER:
            self._draw_game_over_message()

        pygame.display.flip()

    def _draw_grid(self):
        """Draw background grid"""
        for x in range(0, SCREEN_WIDTH, GRID_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (x, 0), (x, SCREEN_HEIGHT))
        for y in range(0, SCREEN_HEIGHT, GRID_SIZE):
            pygame.draw.line(self.screen, GRID_COLOR, (0, y), (SCREEN_WIDTH, y))

    def _draw_snake(self):
        """Draw the snake"""
        for segment in self.snake.get_body():
            x, y = segment
            rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
            pygame.draw.rect(self.screen, SNAKE_COLOR, rect)
            pygame.draw.rect(self.screen, (0, 0, 0), rect, 1)  # Border

    def _draw_food(self):
        """Draw the food"""
        x, y = self.food.get_position()
        rect = pygame.Rect(x * GRID_SIZE, y * GRID_SIZE, GRID_SIZE, GRID_SIZE)
        pygame.draw.rect(self.screen, FOOD_COLOR, rect)
        pygame.draw.rect(self.screen, (0, 0, 0), rect, 1)  # Border

    def _draw_score(self):
        """Draw the score"""
        score_text = self.font.render(f"Score: {self.score}", True, TEXT_COLOR)
        self.screen.blit(score_text, (10, 10))

        length_text = self.font.render(f"Length: {self.snake.get_length()}", True, TEXT_COLOR)
        self.screen.blit(length_text, (10, 50))

    def _draw_paused_message(self):
        """Draw paused message"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        pause_text = self.font.render("PAUSED", True, TEXT_COLOR)
        restart_text = self.font.render("Press SPACE to continue, R to restart", True, TEXT_COLOR)

        self.screen.blit(pause_text, (SCREEN_WIDTH // 2 - pause_text.get_width() // 2, SCREEN_HEIGHT // 2 - 50))
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2))

    def _draw_game_over_message(self):
        """Draw game over message"""
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))

        game_over_text = self.font.render("GAME OVER", True, (255, 0, 0))
        score_text = self.font.render(f"Final Score: {self.score}", True, TEXT_COLOR)
        restart_text = self.font.render("Press R to restart, Q to quit", True, TEXT_COLOR)

        self.screen.blit(game_over_text, (SCREEN_WIDTH // 2 - game_over_text.get_width() // 2, SCREEN_HEIGHT // 2 - 80))
        self.screen.blit(score_text, (SCREEN_WIDTH // 2 - score_text.get_width() // 2, SCREEN_HEIGHT // 2 - 30))
        self.screen.blit(restart_text, (SCREEN_WIDTH // 2 - restart_text.get_width() // 2, SCREEN_HEIGHT // 2 + 20))

    def run(self):
        """Main game loop"""
        running = True

        while running:
            running = self.handle_events()
            self.update()
            self.draw()

            # Control game speed
            self.clock.tick(self.speed)

        pygame.quit()
        sys.exit()