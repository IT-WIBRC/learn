import random
# import colorgram
from math import ceil
from turtle import Turtle, Screen

GAP = 20
RADIUS = 12
GAP_BETWEEN_CIRCLE = 1.5 * RADIUS

# extracted_colors = []
# for color in colorgram.extract('hirst_painting.jpg', 13):
#     r, g, b = color.rgb
#     extracted_colors.append((r, g, b))
#
# print(extracted_colors)

colors_list = [(215, 166, 17), (230, 239, 234), (205, 153, 99), (225, 205, 103), (161, 55, 101), (113, 187, 213), (154, 31, 58), (8, 109, 166), (42, 13, 24), (160, 29, 25)]

screen = Screen()
screen.title("Hirst Painting")
screen.colormode(255)

turtle = Turtle()
turtle.speed("fastest")
turtle.hideturtle()

tutleDimensions = turtle.turtlesize()
drawable_width = screen.window_width() - 2 * GAP - tutleDimensions[0]
drawable_height = screen.window_height() - 2 * GAP - tutleDimensions[1]

def get_random_color():
    return random.choice(colors_list)

def draw_circle_at(p_x, p_y):
    turtle.penup()
    turtle.goto(p_x, p_y)
    turtle.pendown()
    turtle.dot(2 * RADIUS, get_random_color())

def get_possible_element_on_screen(length):
    return ceil(length / (GAP_BETWEEN_CIRCLE + 2 * RADIUS))

def draw_hirst_painting():
    nbr_circles_on_line = get_possible_element_on_screen(drawable_width)
    nbr_circles_on_colum = get_possible_element_on_screen(drawable_height)

    current_height = drawable_height / 2
    current_width = drawable_width / 2

    for colum in range(nbr_circles_on_colum):
        current_x = -1 * current_width
        current_y = -current_height + colum * (GAP_BETWEEN_CIRCLE + 2 * RADIUS)

        for _ in range(nbr_circles_on_line):
            draw_circle_at(current_x, current_y)
            current_x = current_x + GAP_BETWEEN_CIRCLE + 2 * RADIUS

draw_hirst_painting()
screen.exitonclick()