# Snow.py

import turtle
import random as r
import math

screen = turtle.Screen()

screen.bgcolor("DeepSkyBlue3")

snowflakes = []

for i in range(20):
    flake = turtle.Turtle()
    flake.shape("turtle")
    flake.color("snow")

    size = r.randint(1, 3)
    flake.shapesize(size, size)
    flake.teleport(r.randint(-512, 512), r.randint(-512, 512))

    snowflakes.append(flake)

while(True):
    for flake in snowflakes:
        x, y = flake.pos()
        flake.teleport(x, y - 5)

        if y < -screen.window_height() / 4:
            flake.color("red")
            flake.stamp()
            flake.color("snow")

            flake.teleport(r.randint(math.floor(-screen.window_width() / 2), math.floor(screen.window_width() / 2)),
                           screen.window_height() / 2 + 50)

