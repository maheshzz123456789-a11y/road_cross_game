from turtle import *
import random
import time

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]


STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager():
    def __init__(self):
        self.cars = []
        self.car_speed = STARTING_MOVE_DISTANCE
        self.turtle = Turtle()
        self.turtle.hideturtle()



    def create_car(self):
        random_chance = random.randint(1, 6)
        if random_chance == 1:
            new_car = Turtle()
            new_car.shape("square")
            new_car.shapesize(stretch_len=2,stretch_wid=1)
            new_car.penup()
            new_car.color(random.choice(COLORS))
            random_y = random.randint(-250, 250) + STARTING_MOVE_DISTANCE
            new_car.goto(300, random_y)
            self.cars.append(new_car)

    def move_cars(self):
        for car in self.cars:
            car.backward(self.car_speed)

    def game_over(self):
        self.turtle.write(arg = "GAME OVER", align="center", font=("Arial", 40, "bold"))

    def increase_speed(self):
        self.car_speed += MOVE_INCREMENT









