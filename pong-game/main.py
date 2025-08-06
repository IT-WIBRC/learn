import time
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

SCREEN_HEIGH = 600
SCREEN_WIDTH = 800

screen = Screen()
screen.bgcolor("black")
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGH)
screen.title("Pong Game")
screen.tracer(0)

HALF_SCREEN_HEIGHT = SCREEN_HEIGH / 2 - 30

right_paddle = Paddle((380, 0), HALF_SCREEN_HEIGHT)
left_paddle = Paddle((-380, 0), HALF_SCREEN_HEIGHT)

screen.listen()
screen.onkey(key="Up", fun=right_paddle.up)
screen.onkey(key="Down", fun=right_paddle.down)

screen.onkey(key="w", fun=left_paddle.up)
screen.onkey(key="s", fun=left_paddle.down)

ball = Ball()
score_board = Scoreboard()

is_game_on = True
while is_game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    if ball.ycor() == 280 or ball.ycor() == -280:
        ball.bounce_y()

    touch_left_paddle = ball.xcor() == -360 and left_paddle.distance(ball) <=54
    touch_right_paddle = ball.xcor() == 360 and right_paddle.distance(ball) <= 54

    if touch_left_paddle or touch_right_paddle:
        ball.bounce_x()

    if ball.xcor() >= 390:
        score_board.increase_right_score()
        ball.refresh()

    if ball.xcor() <= -390:
        score_board.increase_left_score()
        ball.refresh()

screen.exitonclick()