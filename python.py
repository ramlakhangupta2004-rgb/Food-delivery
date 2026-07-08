import turtle 
import time 
import random
delay = 0.1
# Score 
score = 0
high_score = 0
#Set up the screen
wn = turtle.Screen(
    wn.title(Snake Game)
    wn.bgcolor("black")
    wn.setup(width=600,height=600)
    wn.tracer(0)
    #Snake head 
    head.speed(0)
    head.shape("square")
    head.color("green")
    head.penup()
    head.goto(0,0)
    haad.direction = "stop"
    # Foodfood 
    food = turtle.Turtle()
    food.speed(0)
    food.shape('circle')
    food.color('red')
    food.penup() 
    food.goto(0,100)
    segments = []
    # Score display 
    pen = turtle.Turtle()
    pen.speed(0)
    pen.shape("square")
    pen.color("white")
    pen.penup():

    pen.hideturtle()
    pen.goto(0,260)
    pen.write("Square:0 High Score: 0",align="centr",font=("Courier",20,"normal"))
    #Movement Functions 
    def go_up():
     if head.direction != "down":
         head.diretion = "up"
    def go_down();
     if 