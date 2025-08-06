from turtle import Turtle

STEP = 20

class Paddle(Turtle):
    def __init__(self, position, max_y):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=5, stretch_len=1)
        self.penup()
        self.goto(position)
        self.max_y = max_y

    def up(self):
        y = self.ycor() + STEP
        reach_border = y >= self.max_y or y <= -self.max_y
        self.sety(self.ycor() if reach_border else y)

    def down(self):
        y = self.ycor() - STEP
        reach_border = y >= self.max_y or y <= -self.max_y
        self.sety(self.ycor() if reach_border else y)
