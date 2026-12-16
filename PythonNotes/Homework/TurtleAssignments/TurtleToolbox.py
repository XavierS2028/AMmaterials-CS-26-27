# TurtleToolbox.py

import turtle
import math

class TurtleToolbox:
    @staticmethod
    def anyShape(turtle: turtle.Turtle, numberOfSides: int, sideLength: float, lineColor:str = "black", fillColor:str = ""):
        originalTurtlePos = turtle.pos()
        originalTurtleHeading = turtle.heading()
        originalFillColor = turtle.fillcolor()
        originalPathColor = turtle.color()

        turtle.setheading(0)

        turtle.color(lineColor)
        turtle.fillcolor(fillColor)

        turtle.begin_fill()

        for i in range(numberOfSides):
            turtle.forward(sideLength)
            turtle.right(360 / numberOfSides)

        turtle.end_fill()

        turtle.setposition(originalTurtlePos)
        turtle.setheading(originalTurtleHeading)
        turtle.fillcolor(originalFillColor)
        turtle.color(originalPathColor[0])

    @staticmethod
    def drawShapeInscribed(turtle: turtle.Turtle, x: float, y: float, numberOfSides: int, width: float, lineColor: str = "black", fillColor: str = "none"):
        originalTurtlePos = turtle.pos()
        originalTurtleHeading = turtle.heading()
        originalTurtleColors = turtle.color() # Returns a tuple of pen color and fill color

        sideLength = width * math.sin(180 / numberOfSides)