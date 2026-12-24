import turtle

STEP = 34
EDGE = 3
START = (0, -3)
GEMS = [(-3, -2), (-2, 2), (0, 3), (2, 1), (3, -1), (1, -2)]
ROCKS = [(-2, 0), (-1, 0), (0, 0), (1, 1), (2, -2)]

screen = turtle.Screen()
screen.bgcolor("#101b35")


def make_pen():
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.speed(0)
    return pen


def place(pen, cell):
    pen.goto(cell[0] * STEP, cell[1] * STEP)


board = make_pen()
gems = make_pen()
hud = make_pen()
ship = make_pen()
ship.shape("triangle")
ship.color("#54e8f2")

position = START
remaining = []


def draw_board():
    for x in range(-EDGE, EDGE + 1):
        for y in range(-EDGE, EDGE + 1):
            place(board, (x, y))
            board.dot(29, "#28395b")

    for rock in ROCKS:
        place(board, rock)
        board.dot(23, "#8291ad")


def draw_round():
    gems.clear()
    for cell in remaining:
        place(gems, cell)
        gems.dot(21, "#ffb638")
        gems.dot(11, "#fff1a1")

    hud.clear()
    hud.color("white")
    hud.goto(0, 120)
    score = str(len(GEMS) - len(remaining)) + "/" + str(len(GEMS))
    hud.write("SPACE TREASURE  |  " + score,
              align="center", font=("Arial", 16, "bold"))

    hud.goto(0, -150)
    message = "Arrow keys to move  |  R to restart"
    if not remaining:
        message = "You win! Press R to play again"
    hud.write(message, align="center", font=("Arial", 12, "normal"))


def restart():
    global position, remaining
    position = START
    remaining = GEMS[:]
    ship.setheading(90)
    place(ship, position)
    ship.showturtle()
    draw_round()


def move(dx, dy, heading):
    global position
    if not remaining:
        return

    x, y = position[0] + dx, position[1] + dy
    if abs(x) > EDGE or abs(y) > EDGE or (x, y) in ROCKS:
        return

    position = (x, y)
    ship.setheading(heading)
    place(ship, position)

    if position in remaining:
        remaining.remove(position)
        draw_round()


draw_board()
restart()
screen.onkey(lambda: move(0, 1, 90), "Up")
screen.onkey(lambda: move(0, -1, 270), "Down")
screen.onkey(lambda: move(-1, 0, 180), "Left")
screen.onkey(lambda: move(1, 0, 0), "Right")
screen.onkey(restart, "r")
screen.listen()
screen.mainloop()
