import random
from car import Car

STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10

class CarManager:
    def __init__(self, road_coord):
        self.carList = []
        self.car_speed = STARTING_MOVE_DISTANCE
        self.road_coord = road_coord

    def speed_up(self):
        self.car_speed += MOVE_INCREMENT
        for car in self.carList:
            car.set_speed(self.car_speed)

    def random_position(self):
        x = self.road_coord[0]
        road_coord_height = self.road_coord[1]
        y = random.randint(- road_coord_height, road_coord_height)
        return x,y

    def remove_car_from_list(self, car):
        self.carList.remove(car)

    def create_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            position = self.random_position()
            new_car = Car(position=position, speed=self.car_speed)
            self.carList.append(new_car)




