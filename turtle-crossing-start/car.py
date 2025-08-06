import random
from turtle import Turtle

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]

class Car(Turtle):
    def __init__(self, position, speed):
        super().__init__()
        self.shape("square")
        self.color(self.get_random_color())
        self.shapesize(stretch_len=3, stretch_wid=1)
        self.penup()
        self.setposition(position)
        self.current_speed = speed

    def get_random_color(self):
        return random.choice(COLORS)

    def set_speed(self, speed):
        self.current_speed = speed

    def move(self):
        new_x = self.xcor() - self.current_speed
        self.setx(new_x)