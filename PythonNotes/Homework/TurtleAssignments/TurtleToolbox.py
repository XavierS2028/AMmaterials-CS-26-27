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
        originalPenSize = turtle.pensize()

        sideLength = abs(width * math.sin(math.radians(180 / numberOfSides)))
        firstVertexX = math.cos(math.radians(270 + 180 / numberOfSides)) * (width / 2)
        firstVertexY = math.sin(math.radians(270 + 180 / numberOfSides)) * (width / 2)

        turtle.teleport(firstVertexX + x, firstVertexY + y)
        turtle.setheading(180)

        turtle.pensize(1)
        turtle.color(lineColor, fillColor)
        turtle.begin_fill()

        for i in range(numberOfSides):
            turtle.forward(sideLength)
            turtle.right(360 / numberOfSides)

        turtle.end_fill()

        turtle.teleport(originalTurtlePos[0], originalTurtlePos[1])
        turtle.setheading(originalTurtleHeading)
        turtle.color(originalTurtleColors[0], originalTurtleColors[1])
        turtle.pensize(originalPenSize)


    def __findPointOnCircle(angle: float, diameter: float) -> tuple[float, float]:
        x = math.cos(math.radians(angle)) * (diameter / 2)
        y = math.sin(math.radians(angle)) * (diameter / 2)

        return (x, y)

    @staticmethod
    def drawStar(turtle: turtle.Turtle, x: float, y: float, numberOfPoints: int, outerWidth: float, innerWidth: float, lineColor: str = "black", fillColor: str = "black"):
        originalTurtlePos = turtle.pos()
        originalTurtleHeading = turtle.heading()
        originalTurtleColors = turtle.color() # Returns a tuple of pen color and fill color
        originalPenSize = turtle.pensize()

        turtle.pensize(1)
        turtle.color(lineColor, fillColor)
        turtle.begin_fill()

        currentAngle = 90
        pointToPointAngle = 180 / numberOfPoints
        turtle.teleport(x, y + (outerWidth / 2))

        isInnerCircle = True
        
        for i in range(numberOfPoints * 2):
            currentAngle -= pointToPointAngle

            if isInnerCircle:
                nextPoint = TurtleToolbox.__findPointOnCircle(currentAngle, innerWidth)
                turtle.goto(nextPoint[0] + x, nextPoint[1] + y)
            else:
                nextPoint = TurtleToolbox.__findPointOnCircle(currentAngle, outerWidth)
                turtle.goto(nextPoint[0] + x, nextPoint[1] + y)

            isInnerCircle = not isInnerCircle

        turtle.end_fill()

        turtle.teleport(originalTurtlePos[0], originalTurtlePos[1])
        turtle.setheading(originalTurtleHeading)
        turtle.color(originalTurtleColors[0], originalTurtleColors[1])
        turtle.pensize(originalPenSize)

    @staticmethod
    def drawCircle(turtle: turtle.Turtle, x: float, y: float, diameter: float, color: str):
            originalTurtlePos = turtle.pos()
            originalPenSize = turtle.pensize()
            originalTurtleColors = turtle.color() # Returns a tuple of pen color and fill color

            turtle.color(color, color)
            turtle.pensize(diameter)
            turtle.teleport(x, y)
            turtle.forward(1)

            turtle.teleport(originalTurtlePos[0], originalTurtlePos[1])
            turtle.pensize(originalPenSize)
            turtle.color(originalTurtleColors[0], originalTurtleColors[1])

    # Image string must be a registered shape
    # Register a shape with screen.register_shape()
    @staticmethod
    def drawImage(turtle: turtle.Turtle, x: float, y: float, image: str):
        originalTurtleShape = turtle.shape()
        originalTurtlePos = turtle.pos()

        turtle.teleport(x, y)
        turtle.shape(image)
        turtle.stamp()

        turtle.shape(originalTurtleShape)
        turtle.teleport(originalTurtlePos[0], originalTurtlePos[1])

    @staticmethod
    def drawLine(turtle: turtle.Turtle, 
                 startX: float, 
                 startY: float, 
                 endX: float, 
                 endY: float, 
                 width: float = 1.0, 
                 color: str = "black"):
        originalTurtlePos = turtle.pos()
        originalTurtleHeading = turtle.heading()
        originalTurtleColors = turtle.color()

        turtle.teleport(startX, startY)
        turtle.pensize(width)
        turtle.color(color)
        turtle.goto(endX, endY)

        turtle.teleport(originalTurtlePos[0], originalTurtlePos[1])
        turtle.setheading(originalTurtleHeading)
        turtle.color(originalTurtleColors[0], originalTurtleColors[1])

    @staticmethod
    def drawText(turtle: turtle.Turtle, text: str, fontSize: float, x: float, y: float, align: str = "left"):
        originalTurtlePos = turtle.pos()
        originalTurtleHeading = turtle.heading()

        turtle.teleport(x, y)
        turtle.write(text, align=align, font=("Arial", fontSize, "normal"))

        turtle.teleport(originalTurtlePos[0], originalTurtlePos[1])
        turtle.setheading(originalTurtleHeading)