# ChristmasCard.py

import time

import turtle
import random as r
from TurtleToolbox import TurtleToolbox as TT

t = turtle.Turtle()
screen = turtle.Screen()

screen.register_shape("ChristmasPresent.png")

t.speed(0)

# Draw Christmas Tree
def drawChristmasTree():
    TT.drawShapeInscribed(t, 0, -100, 3, 600, "green", "green")
    TT.drawShapeInscribed(t, 55, -50, 3, 400, "green", "green")
    TT.drawShapeInscribed(t, 80, 0, 3, 300, "green", "green")

    TT.drawShapeInscribed(t, 150, -55, 64, 2, "red", "red")
    TT.drawShapeInscribed(t, 180, -65, 64, 2, "red", "red")
    TT.drawShapeInscribed(t, 180, -85, 64, 2, "red", "red")
    TT.drawShapeInscribed(t, 165, -120, 64, 2, "red", "red")
    TT.drawShapeInscribed(t, 200, -160, 64, 2, "red", "red")
    TT.drawShapeInscribed(t, 150, -200, 64, 2, "red", "red")


# Draw Present
def drawPresent():
    t.shape("present")
    t.shapesize(.5, .5)
    t.teleport(-300, -200)
    t.stamp()

# Draw Star
def drawStar():
    pass

# Draw Snowman
def drawSnowman():
    pass

# Draw Three Other Items
def drawStampedImages():
    pass

# Draw Text
def drawText():
    pass

# Draw Falling Snow (Loop)

drawChristmasTree()
drawPresent()
drawStar()
drawSnowman()
drawStampedImages()
drawText()

screen.mainloop()