import turtle

from scoreboard import Scoreboard
from state_manager import StateManager

screen = turtle.Screen()
screen.title("U.S. States Game")
screen.setup(width=725, height=491)
# Add a new shape
image = "blank_states_img.gif"
screen.addshape(image)

#use it
turtle.shape(image)

state_manager = StateManager()
scoreboard =  Scoreboard()

while not state_manager.are_all_guessed():

    crude_answer_state = screen.textinput(
        title="Guess the State" if scoreboard.get_score() == 0 else f"{scoreboard.get_score()}/50 States Correct",
        prompt="What's another state's name?"
    )

    if crude_answer_state is None:
       scoreboard.game_over()
       break

    answer_state = crude_answer_state.strip().title()
    if answer_state.title() == "Exit":
        screen.tracer(0)
        scoreboard.game_over()
        state_manager.show_missing_states()
        screen.update()
        break

    if answer_state in state_manager.get_states():
        state_manager.add_guessed_state(state_name=answer_state)
        scoreboard.increase_score()

screen.exitonclick()