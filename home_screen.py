"""Creating a Home Screen for the 'Pong Game' that will be using a 
Raspberry Pi and LEGO Technic motors for a physical game experience
"""

from turtle import Screen, Turtle

def draw_home_screen(screen: Screen):
    # The Screen Configuration
    screen.clear()
    screen.bgcolor("black")
    pong_home_screen_writer = Turtle()
    pong_home_screen_writer.hideturtle()
    pong_home_screen_writer.color("white")
    pong_home_screen_writer.penup()
    pong_home_screen_writer.goto(0, 100)
    pong_home_screen_writer.write("PONG GAME", align="center", font=("Courier", 40, "bold"))
    pong_home_screen_writer.goto(0, 20)
    pong_home_screen_writer.write("Double Rotate Lego Motors to Start", align="center", font=("Courier", 20, "normal"))