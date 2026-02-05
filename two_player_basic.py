from turtle import *
from time import sleep, time
from buildhat import Motor
from home_screen import draw_home_screen
from pause_menu import draw_pause_menu

# Initialize Motors and Screen
motor_left = Motor('A')
motor_right = Motor('B')

game_area = Screen()
game_area.title('PONG')
game_area.bgcolor('black')
game_area.tracer(0)
game_area.setworldcoordinates(-200, -170, 200, 170)

# Ball and Paddles
ball = Turtle()
ball.color('white')
ball.shape('circle')
ball.penup()
ball.setpos(0, 0)

paddle_left = Turtle()
paddle_left.color('green')
paddle_left.shape("square")
paddle_left.shapesize(4, 1, 1)
paddle_left.penup()
paddle_left.setpos(-190, 0)

paddle_right = Turtle()
paddle_right.color('blue')
paddle_right.shape("square")
paddle_right.shapesize(4, 1, 1)
paddle_right.penup()
paddle_right.setpos(190, 0)

ball.speed_x = 0.4
ball.speed_y = 0.4

pos_left = 0
pos_right = 0

# --- Game State ---
state = "home"
last_turn_time = 0
pause_writer = None

# Motor Handlers
def moved_left(motor_speed, motor_rpos, motor_apos):
    global pos_left, state, last_turn_time, pause_writer
    pos_left = motor_apos
    now = time()

    # Detect double backward rotation for pause/resume
    if motor_speed < 0:  # Check if the rotation is backward
        if now - last_turn_time < 0.5:  # Check if the second backward rotation is within 0.5 seconds
            if state == "playing":
                state = "paused"
                pause_writer = draw_pause_menu()
            elif state == "paused":
                state = "playing"
                if pause_writer:
                    pause_writer.clear()
    last_turn_time = now

def moved_right(motor_speed, motor_rpos, motor_apos):
    global pos_right
    pos_right = motor_apos

motor_left.when_rotated = moved_left
motor_right.when_rotated = moved_right

# --- Main Loop ---
while True:
    game_area.update()

    if state == "home":
        draw_home_screen(game_area)
        # Wait until either motor is rotated to start
        if abs(pos_left) > 0 or abs(pos_right) > 0:
            motor_left.reset_rotations()
            motor_right.reset_rotations()
            state = "playing"
            game_area.clear()
            game_area.bgcolor("black")

    elif state == "playing":
        # Ball movement
        ball.setx(ball.xcor() + ball.speed_x)
        ball.sety(ball.ycor() + ball.speed_y)

        # Wall bounce
        if ball.ycor() > 160 or ball.ycor() < -160:
            ball.speed_y *= -1

        # Reset ball if out of bounds
        if ball.xcor() > 195 or ball.xcor() < -195:
            ball.hideturtle()
            ball.goto(0, 0)
            ball.showturtle()

        # Paddle positions
        paddle_left.sety(pos_left)
        paddle_right.sety(pos_right)

        # Paddle collisions
        if (-190 < ball.xcor() < -180) and (paddle_left.ycor()-20 < ball.ycor() < paddle_left.ycor()+20):
            ball.setx(-180)
            ball.speed_x *= -1
        if (180 < ball.xcor() < 190) and (paddle_right.ycor()-20 < ball.ycor() < paddle_right.ycor()+20):
            ball.setx(180)
            ball.speed_x *= -1

    elif state == "paused":
        # Do nothing until resumed
        pass