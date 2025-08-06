import time
from turtle import Screen
from car_manager import CarManager
from player import Player
from levelboard import LevelBoard

SCREEN_HEIGHT = 600
SCREEN_WIDTH = 600
PLAYER_STARTING_POSITION = (0, -280)

screen = Screen()
screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
screen.tracer(0)
screen.listen()

player = Player(starting_position=PLAYER_STARTING_POSITION)
player.goto(0, -280)

road_range = (300, 250)
car_manager = CarManager(road_coord=road_range)
level_board = LevelBoard()

screen.onkey(key="Up", fun=player.up)

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    car_manager.create_car()

    for car in car_manager.carList:
        if car.xcor() <= - 360:
            car_manager.remove_car_from_list(car)

        if car.distance(player) < 20:
            game_is_on = False
            level_board.game_over()

        car.move()

    #When at the top
    if player.ycor() >= 280:
        level_board.level_up()
        car_manager.speed_up()
        player.restart()

screen.exitonclick()
