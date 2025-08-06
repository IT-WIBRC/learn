from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 18, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.__score = 0
        self.__high_score = self.__get_high_score()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0, 260)
        self.refresh()

    def increase_score(self):
        self.__score += 1
        self.refresh()
    
    def reset_score(self):
        if self.__score > self.__high_score:
            self.__high_score = self.__score
            self.__set_high_score()
        self.__score = 0
        self.refresh()

    def refresh(self):
        self.clear()
        self.write(f"Score: {self.__score} High Score {self.__high_score}", align=ALIGNMENT, font=FONT)

    @staticmethod
    def __get_high_score():
        high_score = 0
        with open("data.txt", mode="r") as data:
            high_score = int(data.read())

        return high_score

    def __set_high_score(self):
        with open("data.txt", mode="w") as data:
            data.write(str(self.__high_score))