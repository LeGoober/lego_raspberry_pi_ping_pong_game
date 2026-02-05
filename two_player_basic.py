from turtle import Screen, Turtle
from time import sleep
from buildhat import Motor
import sys

# Initialize motors
motor_left = Motor('A')
motor_right = Motor('B')

# Game variables
score_l = 0
score_r = 0
pos_left = 0
pos_right = 0
game_state = "HOME"  # Possible states: HOME, PLAYING, PAUSED, GAME_OVER
winning_score = 5  # Play to 5 points
game_speed = 1.0

# Screen setup
game_area = Screen()
game_area.title("LEGO PONG")
game_area.bgcolor('black')
game_area.tracer(0)
game_area.setworldcoordinates(-200, -170, 200, 170)

# Game objects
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

# Text writer for scores and messages
writer = Turtle()
writer.hideturtle()
writer.color('white')
writer.penup()

# Instruction writer
instr_writer = Turtle()
instr_writer.hideturtle()
instr_writer.color('yellow')
instr_writer.penup()

# Ball speed
ball.speed_x = 0.4
ball.speed_y = 0.4

# Motor handlers
def moved_left(motor_speed, motor_rpos, motor_apos):
    global pos_left
    if game_state == "PLAYING":  # Only move paddles during gameplay
        pos_left = motor_apos

def moved_right(motor_speed, motor_rpos, motor_apos):
    global pos_right
    if game_state == "PLAYING":  # Only move paddles during gameplay
        pos_right = motor_apos

motor_left.when_rotated = moved_left
motor_right.when_rotated = moved_right

# Keyboard controls for pause and menu
def toggle_pause():
    global game_state
    if game_state == "PLAYING":
        game_state = "PAUSED"
        show_pause_screen()
    elif game_state == "PAUSED":
        game_state = "PLAYING"
        hide_message()

def go_to_home():
    global game_state, score_l, score_r
    game_state = "HOME"
    reset_ball()
    score_l = 0
    score_r = 0
    show_home_screen()

def restart_game():
    global game_state, score_l, score_r
    game_state = "PLAYING"
    reset_ball()
    score_l = 0
    score_r = 0
    hide_message()

# Screen display functions
def show_home_screen():
    writer.clear()
    instr_writer.clear()
    
    # Title
    writer.color('cyan')
    writer.setposition(0, 100)
    writer.write("LEGO PONG", font=("Courier", 40, 'bold'), align='center')
    
    # Instructions
    writer.color('white')
    writer.setposition(0, 40)
    writer.write("Turn any motor to start", font=("Courier", 20, 'normal'), align='center')
    
    # Controls info
    instr_writer.setposition(0, -40)
    instr_writer.write("Controls:", font=("Courier", 16, 'bold'), align='center')
    instr_writer.setposition(0, -70)
    instr_writer.write("Green motor = Left paddle", font=("Courier", 14, 'normal'), align='center')
    instr_writer.setposition(0, -95)
    instr_writer.write("Blue motor = Right paddle", font=("Courier", 14, 'normal'), align='center')
    instr_writer.setposition(0, -130)
    instr_writer.write("Press 'p' to pause during game", font=("Courier", 12, 'normal'), align='center')
    instr_writer.setposition(0, -150)
    instr_writer.write("Press 'h' to return to home", font=("Courier", 12, 'normal'), align='center')

def show_pause_screen():
    writer.clear()
    writer.color('orange')
    writer.setposition(0, 0)
    writer.write("PAUSED", font=("Courier", 50, 'bold'), align='center')
    
    instr_writer.clear()
    instr_writer.color('yellow')
    instr_writer.setposition(0, -50)
    instr_writer.write("Press 'p' to resume", font=("Courier", 20, 'normal'), align='center')
    instr_writer.setposition(0, -80)
    instr_writer.write("Press 'h' to return to home", font=("Courier", 16, 'normal'), align='center')

def show_game_over_screen():
    writer.clear()
    
    # Winner announcement
    if score_l >= winning_score:
        winner_text = "GREEN PLAYER WINS!"
        winner_color = 'green'
    else:
        winner_text = "BLUE PLAYER WINS!"
        winner_color = 'blue'
    
    writer.color(winner_color)
    writer.setposition(0, 50)
    writer.write(winner_text, font=("Courier", 30, 'bold'), align='center')
    
    # Final score
    writer.color('white')
    writer.setposition(0, 0)
    writer.write(f"Final Score: {score_l} - {score_r}", font=("Courier", 25, 'normal'), align='center')
    
    # Instructions
    instr_writer.clear()
    instr_writer.color('yellow')
    instr_writer.setposition(0, -50)
    instr_writer.write("Turn any motor to play again", font=("Courier", 20, 'normal'), align='center')
    instr_writer.setposition(0, -80)
    instr_writer.write("Press 'h' to return to home", font=("Courier", 16, 'normal'), align='center')

def hide_message():
    writer.clear()
    instr_writer.clear()

def update_score_display():
    writer.clear()
    writer.color('grey')
    writer.setposition(0, 150)
    writer.write(f'{score_l} - {score_r}', font=("Courier", 30, 'bold'), align='center')

def reset_ball():
    ball.hideturtle()
    ball.goto(0, 0)
    ball.showturtle()
    # Randomize initial direction
    ball.speed_x = 0.4 * game_speed
    ball.speed_y = 0.4 * game_speed
    # Randomize direction
    import random
    if random.random() > 0.5:
        ball.speed_x *= -1
    if random.random() > 0.5:
        ball.speed_y *= -1

# Set up keyboard controls
game_area.listen()
game_area.onkeypress(toggle_pause, "p")
game_area.onkeypress(go_to_home, "h")
game_area.onkeypress(restart_game, "r")

# Show home screen initially
show_home_screen()

# Main game loop
while True:
    game_area.update()
    
    # Check for game state transitions
    if game_state == "HOME":
        # Check if any motor is moved to start the game
        if motor_left.get_aposition() != 0 or motor_right.get_aposition() != 0:
            game_state = "PLAYING"
            hide_message()
            update_score_display()
            reset_ball()
    
    elif game_state == "GAME_OVER":
        # Check if any motor is moved to restart
        if motor_left.get_aposition() != 0 or motor_right.get_aposition() != 0:
            game_state = "PLAYING"
            score_l = 0
            score_r = 0
            hide_message()
            update_score_display()
            reset_ball()
    
    elif game_state == "PLAYING":
        # Update ball position
        ball.setx(ball.xcor() + ball.speed_x)
        ball.sety(ball.ycor() + ball.speed_y)
        
        # Update paddle positions
        paddle_left.sety(pos_left)
        paddle_right.sety(pos_right)
        
        # Ball collision with walls
        if ball.ycor() > 160:
            ball.speed_y *= -1
        if ball.ycor() < -160:
            ball.speed_y *= -1
        
        # Ball collision with paddles
        if (ball.xcor() < -180 and ball.xcor() > -190) and (ball.ycor() < paddle_left.ycor() + 20 and ball.ycor() > paddle_left.ycor() - 20):
            ball.setx(-180)
            ball.speed_x *= -1
            # Slightly increase speed after each hit
            ball.speed_x *= 1.05
            ball.speed_y *= 1.05
        
        if (ball.xcor() > 180 and ball.xcor() < 190) and (ball.ycor() < paddle_right.ycor() + 20 and ball.ycor() > paddle_right.ycor() - 20):
            ball.setx(180)
            ball.speed_x *= -1
            # Slightly increase speed after each hit
            ball.speed_x *= 1.05
            ball.speed_y *= 1.05
        
        # Scoring
        if ball.xcor() > 195:  # Right player scores
            score_l += 1
            update_score_display()
            reset_ball()
            
        if ball.xcor() < -195:  # Left player scores
            score_r += 1
            update_score_display()
            reset_ball()
        
        # Check for game over
        if score_l >= winning_score or score_r >= winning_score:
            game_state = "GAME_OVER"
            show_game_over_screen()
    
    # Small delay to control game speed
    sleep(0.01)