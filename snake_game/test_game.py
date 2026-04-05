"""
Simple test script to verify game logic
"""

from snake import Snake
from food import Food
from config import *

def test_snake_movement():
    """Test basic snake movement"""
    snake = Snake()
    initial_head = snake.get_head()
    snake.change_direction(RIGHT)
    snake.move()
    new_head = snake.get_head()

    print(f"Initial head: {initial_head}")
    print(f"New head: {new_head}")
    print(f"Movement correct: {new_head[0] > initial_head[0]}")
    return new_head[0] > initial_head[0]

def test_snake_growth():
    """Test snake growth when eating food"""
    snake = Snake()
    initial_length = snake.get_length()
    snake.grow()
    snake.move()  # Move to trigger growth
    new_length = snake.get_length()

    print(f"Initial length: {initial_length}")
    print(f"New length: {new_length}")
    print(f"Growth correct: {new_length > initial_length}")
    return new_length > initial_length

def test_food_collision():
    """Test food collision detection"""
    snake = Snake()
    food = Food()

    # Manually place food at snake head for testing
    head = snake.get_head()
    food.position = head

    collision = food.check_collision(head)
    print(f"Food collision detected: {collision}")
    return collision

def test_collision_detection():
    """Test wall and self collision"""
    snake = Snake()

    # Test wall collision by moving snake to edge
    snake.body = [(0, 0)]  # Place snake at top-left corner
    snake.direction = LEFT
    snake.next_direction = LEFT
    snake.move()
    wall_collision = snake.check_collision()

    # Reset snake for self collision test
    snake.reset()
    # Create self collision scenario
    snake.body = [(5, 5), (4, 5), (3, 5), (5, 5)]  # Head at (5,5), body contains (5,5)
    self_collision = snake.check_collision()

    print(f"Wall collision detected: {wall_collision}")
    print(f"Self collision detected: {self_collision}")
    return wall_collision and self_collision

def run_tests():
    """Run all tests"""
    print("Running Snake Game tests...\n")

    tests = [
        ("Snake Movement", test_snake_movement),
        ("Snake Growth", test_snake_growth),
        ("Food Collision", test_food_collision),
        ("Collision Detection", test_collision_detection)
    ]

    results = []
    for test_name, test_func in tests:
        print(f"Testing {test_name}:")
        try:
            result = test_func()
            results.append((test_name, result))
            print(f"[PASS] {test_name}: {'PASS' if result else 'FAIL'}\n")
        except Exception as e:
            print(f"[ERROR] {test_name}: ERROR - {e}\n")
            results.append((test_name, False))

    print("Test Summary:")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    print(f"Passed: {passed}/{total}")

    if passed == total:
        print("All tests passed! Game logic is working correctly.")
    else:
        print("Some tests failed. Check the implementation.")

if __name__ == "__main__":
    run_tests()