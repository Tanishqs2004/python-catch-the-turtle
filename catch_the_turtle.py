import turtle
import random
import time

# Screen setup
wn = turtle.Screen()
wn.title("Catch the Turtle!")
wn.bgcolor("black")
wn.setup(width=600, height=600)

# Score variables
score = 0
game_time = 20  # seconds

# Turtle for display
catch_turtle = turtle.Turtle()
catch_turtle.shape("turtle")
catch_turtle.color("lime")
catch_turtle.penup()
catch_turtle.speed(0)

# Score display turtle
score_display = turtle.Turtle()
score_display.hideturtle()
score_display.color("white")
score_display.penup()
score_display.goto(0, 260)
score_display.write(f"Score: {score}", align="center", font=("Arial", 16, "bold"))

# Timer display turtle
timer_display = turtle.Turtle()
timer_display.hideturtle()
timer_display.color("yellow")
timer_display.penup()
timer_display.goto(0, 230)

# Functions
def update_score():
    global score
    score += 1
    score_display.clear()
    score_display.write(f"Score: {score}", align="center", font=("Arial", 16, "bold"))

def move_turtle():
    x = random.randint(-250, 250)
    y = random.randint(-250, 250)
    catch_turtle.goto(x, y)

def catch(x, y):
    update_score()
    move_turtle()

def countdown(t):
    while t > 0:
        timer_display.clear()
        timer_display.write(f"Time Left: {t}", align="center", font=("Arial", 16, "bold"))
        time.sleep(1)
        t -= 1
    timer_display.clear()
    timer_display.write("Game Over!", align="center", font=("Arial", 20, "bold"))
    catch_turtle.hideturtle()
    wn.update()

# Game setup
catch_turtle.onclick(catch)
move_turtle()

# Run countdown in the background
turtle.ontimer(lambda: countdown(game_time), 100)

# Keep window open
wn.mainloop()
