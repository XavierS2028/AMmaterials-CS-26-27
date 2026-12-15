# Polygon.py

import turtle

screen = turtle.Screen()
t = turtle.Turtle()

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


t.speed(0)

anyShape(t, 4, 50, "magenta", "magenta")
anyShape(t, 1000, 1)

screen.mainloop()