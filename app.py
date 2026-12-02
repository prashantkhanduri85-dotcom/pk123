import random
import time
import turtle

WIDTH = 600
HEIGHT = 600
SEGMENT_SIZE = 20
DELAY = 0.12

# Set up the screen
screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=WIDTH, height=HEIGHT)
screen.tracer(0)

# Score tracking
score = 0
high_score = 0

# Snake head
head = turtle.Turtle()
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Scoreboard
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, HEIGHT // 2 - 40)
pen.write("Score: 0  High Score: 0", align="center", font=("Courier", 18, "bold"))

segments = []


def update_scoreboard():
    pen.clear()
    pen.write(
        f"Score: {score}  High Score: {high_score}",
        align="center",
        font=("Courier", 18, "bold"),
    )


def move_food():
    max_x = (WIDTH // 2) - SEGMENT_SIZE
    max_y = (HEIGHT // 2) - SEGMENT_SIZE - 40
    x = random.randrange(-max_x, max_x + 1, SEGMENT_SIZE)
    y = random.randrange(-max_y, max_y + 1, SEGMENT_SIZE)
    food.goto(x, y)


def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def move():
    if head.direction == "up":
        head.sety(head.ycor() + SEGMENT_SIZE)
    elif head.direction == "down":
        head.sety(head.ycor() - SEGMENT_SIZE)
    elif head.direction == "left":
        head.setx(head.xcor() - SEGMENT_SIZE)
    elif head.direction == "right":
        head.setx(head.xcor() + SEGMENT_SIZE)


def reset_game():
    global score, DELAY
    time.sleep(0.5)
    head.goto(0, 0)
    head.direction = "stop"

    for seg in segments:
        seg.goto(1000, 1000)
    segments.clear()

    score = 0
    DELAY = 0.12
    update_scoreboard()


# Keyboard bindings (Arrow keys + WASD)
screen.listen()
screen.onkey(go_up, "Up")
screen.onkey(go_down, "Down")
screen.onkey(go_left, "Left")
screen.onkey(go_right, "Right")
screen.onkey(go_up, "w")
screen.onkey(go_down, "s")
screen.onkey(go_left, "a")
screen.onkey(go_right, "d")

move_food()

# Main game loop
while True:
    screen.update()

    # Check wall collision
    boundary_x = (WIDTH // 2) - (SEGMENT_SIZE // 2)
    boundary_y = (HEIGHT // 2) - (SEGMENT_SIZE // 2)
    if (
        head.xcor() > boundary_x
        or head.xcor() < -boundary_x
        or head.ycor() > boundary_y
        or head.ycor() < -boundary_y
    ):
        reset_game()

    # Check food collision
    if head.distance(food) < SEGMENT_SIZE:
        move_food()

        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()
        segments.append(new_segment)

        score += 10
        if score > high_score:
            high_score = score
        DELAY = max(0.05, DELAY - 0.002)
        update_scoreboard()

    # Move tail segments in reverse order
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # Check self collision
    for segment in segments:
        if segment.distance(head) < SEGMENT_SIZE // 2:
            reset_game()

    time.sleep(DELAY)