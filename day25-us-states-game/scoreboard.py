from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Courier", 20, "bold")
MAX_SCORE = 50

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.__score = 0
        self.__high_score = self.__get_high_score()
        self.color("purple")
        self.penup()
        self.hideturtle()
        self.goto(0, 200)

    def get_score(self):
        return self.__score

    def set_score(self, score):
        self.__score = score

    def increase_score(self):
        self.__score += 1

    def reset_score(self):
        if self.get_score() > self.__high_score:
            self.__high_score = self.get_score()
            self.__set_high_score()
        self.set_score(0)

    def format_score(self):
        return f"Score: {self.get_score()}/{MAX_SCORE} High Score {self.__high_score}/{MAX_SCORE}"

    def game_over(self):
        self.write(self.format_score(), align=ALIGNMENT, font=FONT)
        self.reset_score()

    @staticmethod
    def __get_high_score():
        high_score = 0
        with open("data.txt", mode="r") as data:
            high_score = int(data.read())

        return high_score

    def __set_high_score(self):
        with open("data.txt", mode="w") as data:
            data.write(str(self.__high_score))