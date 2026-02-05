"""
Creating the Pause Menu for the 'Pong Game' that will be using a 
Raspberry Pi and LEGO Technic motors for a physical game experience
"""
from turtle import Turtle

def draw_pause_menu():
    pong_pause_screen_writer = Turtle()
    pong_pause_screen_writer.hideturtle()
    pong_pause_screen_writer.color("yellow")
    pong_pause_screen_writer.penup()
    pong_pause_screen_writer.goto(0, 0)
    pong_pause_screen_writer.write("GAME PAUSED", align="center", font=("Courier", 30, "bold"))
    pong_pause_screen_writer.goto(0, -40)
    pong_pause_screen_writer.write("Double Rotate Lego Motors to Resume", align="center", font=("Courier", 16, "normal"))
    return pong_pause_screen_writer