from turtle import Turtle

class StateManager:
    def __init__(self):
        with open("50_states.csv") as state_file:
            self._states = {}
            for line in state_file.readlines():
                if not line.startswith("state"):
                    state = line.strip()
                    name, x, y = state.split(",")
                    self._states[name] = (int(x), int(y))
        self._guessed = []

    def get_state(self, state_name):
        return self._states[state_name]

    def get_states(self):
        return self._states.keys()

    def are_all_guessed(self):
        return len(self._states) == len(self._guessed)

    @staticmethod
    def __add_new_turtle_guessed_state(state_name, position, color="black"):
        state_turtle = Turtle()
        state_turtle.hideturtle()
        state_turtle.penup()
        state_turtle.color(color)
        state_turtle.goto(position)
        state_turtle.write(arg=state_name, align="center", font=("Arial", 9, "bold"))

    def add_guessed_state(self, state_name):
        if state_name not in self._guessed:
            x, y = self.get_state(state_name)
            self.__add_new_turtle_guessed_state(state_name=state_name, position=(x, y))
            self._guessed.append(state_name)

    def show_missing_states(self):
        for state_name in self.get_states():
            if state_name not in self._guessed:
                self.__add_new_turtle_guessed_state(state_name=state_name, position=self._states[state_name], color="red")
