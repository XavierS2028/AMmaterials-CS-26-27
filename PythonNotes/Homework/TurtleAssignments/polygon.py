# Polygon.py

import turtle

screen = turtle.Screen()
t = turtle.Turtle()

def anyShape(turtle: turtle.Turtle, numberOfSides: int, sideLength: float):
    originalTurtlePos = turtle.pos()
    originalTurtleHeading = turtle.heading()

    turtle.setheading(0)

    for i in range(numberOfSides):
        turtle.forward(sideLength)
        turtle.right(360 / numberOfSides)


    turtle.setposition(originalTurtlePos)
    turtle.setheading(originalTurtleHeading)

anyShape(t, 4, 50)
anyShape(t, 1000, 1)

screen.mainloop()