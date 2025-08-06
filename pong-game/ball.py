from turtle import Turtle
BALL_STEP = 5

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.shapesize(stretch_wid=1.1, stretch_len=1.1)
        self.x_move = BALL_STEP
        self.y_move = BALL_STEP
        self.move_speed = 0.04

    def move(self):
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        new_pos = (new_x, new_y)
        self.setpos(new_pos)

    def bounce_y(self):
        self.y_move *= -1

    def bounce_x(self):
        self.x_move *= -1
        self.move_speed *= 0.8

    def refresh(self):
        self.setpos(0,0)
        self.move_speed = 0.1
        self.bounce_x()