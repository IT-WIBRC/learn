from turtle import Turtle

MOVE_DISTANCE = 10

class Player(Turtle):
    def __init__(self, starting_position):
        super().__init__()
        self.shape("turtle")
        self.color("black")
        self.penup()
        self.starting_position = starting_position
        self.restart()
        self.left(90)

    def restart(self):
        self.setposition(self.starting_position)

    def up(self):
        new_y = self.ycor() + MOVE_DISTANCE
        self.sety(new_y)
