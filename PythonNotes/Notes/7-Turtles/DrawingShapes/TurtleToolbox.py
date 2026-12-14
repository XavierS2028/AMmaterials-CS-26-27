# TurtleToolbox.py

import turtle
from turtle import Vec2D

class Toolbox:
    @staticmethod
    def draw_square(centerPos: tuple[int, int], width: float):
        originalTurtlePos = turtle.pos()
        originalTurtleHeading = turtle.heading()

        turtle.teleport(centerPos + width/2, centerPos + width / 2)
        turtle.setheading(180)

        turtle.begin_poly()

        for i in range(4):
            turtle.forward(width)
            turtle.left(90)

        turtle.end_poly()

        turtle.setheading(originalTurtleHeading)
        turtle.setposition(originalTurtlePos[0], originalTurtlePos[1])