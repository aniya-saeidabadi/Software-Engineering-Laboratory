# بازی مار در ترمینال
# بدون نیاز به Pygame یا هیچ کتابخانه جانبی

import os
import random
import sys
import time
from contextlib import contextmanager

WIDTH = 30
HEIGHT = 16
DELAY = 0.13

# نماد هر میوه و امتیاز آن
FRUITS = [
    ("g", 2, "سیب سبز"),
    ("r", 4, "سیب قرمز"),
    ("w", 10, "هندوانه"),
    ("s", 15, "توت فرنگی"),
    ("b", 20, "موز"),
    ("o", 25, "پرتقال"),
    ("p", 50, "هلو"),
]

DIRECTIONS = {
    "w": (0, -1),
    "s": (0, 1),
    "a": (-1, 0),
    "d": (1, 0),
}


@contextmanager
def keyboard_input():
    """فعال کردن دریافت کلید بدون نیاز به فشردن Enter."""
    if os.name == "nt":
        import msvcrt
        try:
            yield lambda: msvcrt.getwch().lower() if msvcrt.kbhit() else None
        finally:
            pass
    else:
        import select
        import termios
        import tty

        file_descriptor = sys.stdin.fileno()
        old_settings = termios.tcgetattr(file_descriptor)
        try:
            tty.setcbreak(file_descriptor)

            def read_key():
                ready, _, _ = select.select([sys.stdin], [], [], 0)
                return sys.stdin.read(1).lower() if ready else None

            yield read_key
        finally:
            termios.tcsetattr(file_descriptor, termios.TCSADRAIN, old_settings)


def random_empty_position(snake):
    """انتخاب یک خانه خالی برای میوه."""
    empty_cells = [
        (x, y)
        for x in range(WIDTH)
        for y in range(HEIGHT)
        if (x, y) not in snake
    ]
    return random.choice(empty_cells) if empty_cells else None


def new_game():
    """ساخت وضعیت اولیه بازی."""
    center_x = WIDTH // 2
    center_y = HEIGHT // 2
    snake = [
        (center_x, center_y),
        (center_x - 1, center_y),
        (center_x - 2, center_y),
    ]
    direction = (1, 0)
    fruit_position = random_empty_position(snake)
    fruit = random.choice(FRUITS)
    return snake, direction, fruit_position, fruit, 0


def draw_game(snake, fruit_position, fruit, score):
    """نمایش مار، میوه و امتیاز در ترمینال."""
    board = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]

    if fruit_position is not None:
        x, y = fruit_position
        board[y][x] = fruit[0]

    for index, (x, y) in enumerate(snake):
        board[y][x] = "@" if index == 0 else "O"

    lines = [
        "+" + "-" * WIDTH + "+",
        *("|" + "".join(row) + "|" for row in board),
        "+" + "-" * WIDTH + "+",
        f" امتیاز: {score}",
        " میوه‌ها: g=سیب سبز(2)  r=سیب قرمز(4)  w=هندوانه(10)",
        "           s=توت‌فرنگی(15)  b=موز(20)  o=پرتقال(25)  p=هلو(50)",
        " حرکت: W بالا | S پایین | A چپ | D راست | Q خروج",
    ]

    # مکان‌نما به ابتدای ترمینال برمی‌گردد تا صفحه پیوسته به‌روز شود.
    sys.stdout.write("\033[H" + "\n".join(lines) + "\n")
    sys.stdout.flush()


def show_game_over(score):
    print("\nبازی تمام شد!")
    print(f"امتیاز نهایی: {score}")
    print("برای بازی دوباره R و برای خروج Q را بزنید.")


def main():
    snake, direction, fruit_position, fruit, score = new_game()
    next_direction = direction

    # پاک کردن صفحه و مخفی کردن مکان‌نمای ترمینال
    print("\033[2J\033[H\033[?25l", end="")
    try:
        with keyboard_input() as read_key:
            while True:
                key = read_key()

                if key == "q":
                    break

                if key == "r" and fruit_position is None:
                    snake, direction, fruit_position, fruit, score = new_game()
                    next_direction = direction

                if key in DIRECTIONS:
                    chosen_direction = DIRECTIONS[key]
                    # اجازه برگشت مستقیم به سمت مخالف داده نمی‌شود.
                    if chosen_direction != (-direction[0], -direction[1]):
                        next_direction = chosen_direction

                direction = next_direction
                head_x, head_y = snake[0]
                new_head = (head_x + direction[0], head_y + direction[1])

                hit_wall = (
                    new_head[0] < 0 or new_head[0] >= WIDTH
                    or new_head[1] < 0 or new_head[1] >= HEIGHT
                )
                eating = new_head == fruit_position
                body_to_check = snake if eating else snake[:-1]
                hit_self = new_head in body_to_check

                if hit_wall or hit_self:
                    draw_game(snake, fruit_position, fruit, score)
                    show_game_over(score)

                    while True:
                        key = read_key()
                        if key == "q":
                            return
                        if key == "r":
                            snake, direction, fruit_position, fruit, score = new_game()
                            next_direction = direction
                            break
                        time.sleep(0.03)
                    continue

                snake.insert(0, new_head)

                if eating:
                    score += fruit[1]
                    fruit_position = random_empty_position(snake)
                    if fruit_position is not None:
                        fruit = random.choice(FRUITS)
                    else:
                        draw_game(snake, fruit_position, fruit, score)
                        show_game_over(score)
                        while True:
                            key = read_key()
                            if key == "q":
                                return
                            if key == "r":
                                snake, direction, fruit_position, fruit, score = new_game()
                                next_direction = direction
                                break
                            time.sleep(0.03)
                else:
                    snake.pop()

                draw_game(snake, fruit_position, fruit, score)
                time.sleep(DELAY)
    finally:
        # نمایش دوباره مکان‌نما و بازگرداندن وضعیت عادی ترمینال
        print("\033[?25h\033[0m")
    print("از بازی خارج شدید.")


if __name__ == "__main__":
    main()
