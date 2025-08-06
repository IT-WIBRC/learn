from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Courier", 50, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.l_score = 0
        self.r_score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.refresh()

    def increase_left_score(self):
        self.l_score += 1
        self.refresh()

    def increase_right_score(self):
        self.r_score += 1
        self.refresh()

    def refresh(self):
        self.clear()
        self.goto(-50, 200)
        self.write(self.l_score, align=ALIGNMENT, font=FONT)
        self.goto(50, 200)
        self.write(self.r_score, align=ALIGNMENT, font=FONT)
