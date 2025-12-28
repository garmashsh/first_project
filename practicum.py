from random import choice

import pygame

SCREEN_WIDTH, SCREEN_HEIGHT = 640, 480
GRID_SIZE = 20
GRID_WIDTH = SCREEN_WIDTH // GRID_SIZE
GRID_HEIGHT = SCREEN_HEIGHT // GRID_SIZE

UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)

BOARD_BACKGROUND_COLOR = (0, 0, 0)
BORDER_COLOR = (93, 216, 228)
APPLE_COLOR = (255, 0, 0)
SNAKE_COLOR = (0, 255, 0)

SPEED = 10

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), 0, 32)
pygame.display.set_caption('Змейка')
clock = pygame.time.Clock()


class GameObject():
    """Базовый класс для любого объекта на поле"""

    def __init__(self, position=(0, 0), body_color=(0, 0, 0)):
        """Функция инициализирует объект на плоскости"""
        self.position = position
        self.body_color = body_color

    def draw(self):
        """Заготовка под будущую зарисовку объекта на плоскости"""
        pass


class Apple(GameObject):
    """Класс яблоко на поле"""

    def __init__(self, snake_positions=None):
        """Функция инициализирует объект яблока"""
        if snake_positions is None:
            snake_positions = []
        super().__init__(body_color=APPLE_COLOR)
        self.randomize_position(snake_positions)

    def draw(self):
        """Функция рисует яблоко на плоскости"""
        rect = pygame.Rect(self.position, (GRID_SIZE, GRID_SIZE))
        pygame.draw.rect(screen, self.body_color, rect)
        pygame.draw.rect(screen, BORDER_COLOR, rect, 1)

    def randomize_position(self, snake_positions):
        """Функция устанавливает яблоку случайную позицию на поле"""
        good_poz = []
        for table in range(GRID_WIDTH):
            for row in range(GRID_HEIGHT):
                try_poz = (table * GRID_SIZE, row * GRID_SIZE)
                if try_poz not in snake_positions:
                    good_poz.append(try_poz)
        if good_poz:
            position = choice(good_poz)
            self.position = position
        else:
            self.position = (0, 0)

    def get_position(self):
        """Функция выдает позицию яблока на поле"""
        return self.position


class Snake(GameObject):
    """Класс змейки на поле, с головой и хвостом"""

    def __init__(self):
        """Функция инициализирует объект змеи на поле"""
        super().__init__(body_color=SNAKE_COLOR)
        self.reset()

    def reset(self):
        """Функция пересоздает змею на плоскости"""
        start_x = SCREEN_WIDTH // 2
        start_y = SCREEN_HEIGHT // 2
        start_x = (start_x // GRID_SIZE) * GRID_SIZE
        start_y = (start_y // GRID_SIZE) * GRID_SIZE
        self.length = 1
        self.positions = [(start_x, start_y)]
        self.direction = RIGHT
        self.next_direction = None
        self.last = None

    def update_direction(self):
        """Функция меняет направление движения змеи"""
        if self.next_direction:
            self.direction = self.next_direction
            self.next_direction = None

    def get_head_position(self):
        """Функция возвращает позицию головы змеи"""
        return self.positions[-1]

    def move(self, apple):
        """Функция отвечает за перемещение змеи по плоскости"""
        head = self.get_head_position()
        dr = self.direction
        new_position = (head[0] + dr[0] * GRID_SIZE,
                        head[1] + dr[1] * GRID_SIZE)
        if new_position[0] >= SCREEN_WIDTH:
            new_position = (0, new_position[1])
        elif new_position[0] < 0:
            new_position = (SCREEN_WIDTH - GRID_SIZE, new_position[1])
        if new_position[1] >= SCREEN_HEIGHT:
            new_position = (new_position[0], 0)
        elif new_position[1] < 0:
            new_position = (new_position[0], SCREEN_HEIGHT - GRID_SIZE)
        self.position = new_position
        self.positions.append(self.position)
        if self.position != apple.get_position():
            self.last = self.positions.pop(0)
        else:
            apple.randomize_position(self.positions)
        if self.position in self.positions[:-1]:
            self.reset()

    def draw(self):
        """Функция отрисовывает змею на плоскости"""
        for position in self.positions:
            rect = pygame.Rect(position, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, self.body_color, rect)
            pygame.draw.rect(screen, BORDER_COLOR, rect, 1)
        if self.last:
            last_rect = pygame.Rect(self.last, (GRID_SIZE, GRID_SIZE))
            pygame.draw.rect(screen, BOARD_BACKGROUND_COLOR, last_rect)


def handle_keys(snake):
    """Обработка нажатий клавиш"""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake.direction != DOWN:
                snake.next_direction = UP
            elif event.key == pygame.K_DOWN and snake.direction != UP:
                snake.next_direction = DOWN
            elif event.key == pygame.K_LEFT and snake.direction != RIGHT:
                snake.next_direction = LEFT
            elif event.key == pygame.K_RIGHT and snake.direction != LEFT:
                snake.next_direction = RIGHT


def main():
    """Основная функция игры"""
    pygame.init()
    snake = Snake()
    apple = Apple(snake.positions)
    while True:
        clock.tick(SPEED)
        handle_keys(snake)
        snake.update_direction()
        snake.move(apple)
        screen.fill(BOARD_BACKGROUND_COLOR)
        apple.draw()
        snake.draw()
        pygame.display.update()


if __name__ == '__main__':
    main()
