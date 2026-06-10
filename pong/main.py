from turtle import Screen
from ball import Ball
from paddle import Paddle
from scoreboard import ScoreBoard
import time


screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
scoreboard = ScoreBoard()
screen.listen()
screen.onkey(r_paddle.move_up, "Up")
screen.onkey(r_paddle.move_down, "Down")
screen.onkey(l_paddle.move_up, "w")
screen.onkey(l_paddle.move_down, "s")


game_on = True
while game_on:
    time.sleep(0.1)
    screen.update()
    ball.move()
    #DETECT UPPER WALL COLLISION
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()
    #DETECT BALL AND PADDLE COLLISION
    if ball.distance(r_paddle) < 50 and ball.xcor() > 320 or  ball.distance(l_paddle) < 50 and ball.xcor() < -320 :
        print("Made contact")
        ball.bounce_x()
    #DETECT RIGHT WALL COLLISION
    if ball.xcor() > 380:
        ball.reset_position()
        scoreboard.left_score()
    #DETECT LEFT WALL COLLISION
    if  ball.xcor() < -380:
        ball.reset_position()
        scoreboard.right_score()



screen.exitonclick()
