from turtle import Turtle, Screen

arthur = Turtle()

def move_forward():
    arthur.forward(10)

def move_backward():
    arthur.backward(10)

def clockwise():
    arthur.right(10)

def counter_clockwise():
    arthur.left(10)

def clear():
    arthur.clear()
    arthur.penup()
    arthur.home()
    arthur.pendown()

screen = Screen()
screen.onkey(key="W", fun=move_forward)
screen.onkey(key="S", fun=move_backward)
screen.onkey(key="A", fun=counter_clockwise)
screen.onkey(key="D", fun=clockwise)
screen.onkey(key="C", fun=clear)

screen.listen()
screen.exitonclick()