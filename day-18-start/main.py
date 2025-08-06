import random
from turtle import Turtle, Screen

arthur = Turtle()

# --- Drawing a square
# square_side = 100
# # Set turtle position do have the center of the screen as the square's center
# arthur.teleport(square_side / 2, square_side / 2)
#
# for _ in range(4):
#     arthur.right(90)
#     arthur.forward(square_side)


# Drawing a dash line
#
# for _ in range(20):
#     arthur.forward(10)
#     arthur.penup()
#     arthur.forward(10)
#     arthur.pendown()

# Many figures
colored_turtles = ["cyan", "orange", "purple", "magenta", "brown", "gray", "brown", "yellow", "red"]
# arthur.color(colored_turtles[0])
# arthur.forward(100)
# for side in range(3, 11):
#     for each_side in range(side):
#         arthur.right(360 / side)
#         arthur.forward(100)
#     arthur.color(colored_turtles[side - 2])

# Random walk
# directions = [0, 90, 180, 270]
# arthur.speed("fast")
# arthur.pensize(15)
#
# def random_walk():
#     arthur.forward(30)
#     arthur.setheading(random.choice(directions))

def random_rgb_color():
    r = random.randint(0, 255) / 255
    g = random.randint(0, 255) / 255
    b = random.randint(0, 255) / 255

    return r, g, b

# for _ in range(200):
#     rgb_color = random_rgb_color()
#     arthur.color(rgb_color)
#     random_walk()

# Spirograph
def draw_spirograph(size_of_gap):
    for _ in range(int(360 / size_of_gap)):
        arthur.circle(100)
        arthur.color(random_rgb_color())
        arthur.setheading(arthur.heading() + size_of_gap)

arthur.speed("fastest")
draw_spirograph(5)

screen = Screen()
screen.exitonclick()