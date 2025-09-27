import turtle

BRANCH_LENGTH = 100
ANGLE = 45
SCALE_FACTOR = 0.7
WIDTH = 2


def draw_thin_pythagorean_tree(t, length, depth):
    """
    Draws a fractal "Thin Pythagorean Tree" using recursion.

    t: turtle object
    length: current length of the branch
    depth: current recursion level
    """

    if depth == 0:
        return

    t.forward(length)

    # Save the current state (position and heading)
    current_pos = t.pos()
    current_heading = t.heading()

    t.left(ANGLE)
    draw_thin_pythagorean_tree(t, length * SCALE_FACTOR, depth - 1)

    # Restore position and heading
    t.penup()
    t.goto(current_pos)
    t.setheading(current_heading)
    t.pendown()

    t.right(ANGLE)
    draw_thin_pythagorean_tree(t, length * SCALE_FACTOR, depth - 1)


if __name__ == "__main__":
    while True:
        try:
            level_input = input("Введіть рівень рекурсії (наприклад, 1-10): ")
            max_level = int(level_input)
            if 1 <= max_level <= 10:
                break
            else:
                print("Рівень має бути цілим числом від 1 до 10.")
        except ValueError:
            print("Невірний ввід. Спробуйте ще раз.")

    screen = turtle.Screen()
    screen.setup(width=800, height=800)
    screen.bgcolor("white")

    t = turtle.Turtle()
    t.hideturtle()
    t.color("green")
    t.speed("fastest")
    t.width(WIDTH)

    t.penup()
    t.goto(0, -300)
    t.pendown()
    t.left(90)  # Start facing North

    draw_thin_pythagorean_tree(t, BRANCH_LENGTH, max_level)

    turtle.done()
