from turtle import Turtle

FONT = ("Courier", 15, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 0
        self.hideturtle()
        self.penup()
        self.color("black")
        self.goto(-250,275)
        self.update_level()

    def update_level(self):
        self.clear()
        self.write(arg=f"level {self.level}", align="center", font=FONT)
        self.level += 1

