# from turtle import Turtle, Screen
#
# arthur = Turtle()
# arthur.shape("turtle")
# arthur.color("coral")
# arthur.forward(100)
#
# screen = Screen()
# screen.exitonclick()

from prettytable import PrettyTable

table = PrettyTable()

table.add_column("Pokemon Name", ["Pikachu", "Squirtle", "Charmander"])
table.add_column("Type", ["Electric", "Water", "Fire"])

table.align = "l"

print(table)

