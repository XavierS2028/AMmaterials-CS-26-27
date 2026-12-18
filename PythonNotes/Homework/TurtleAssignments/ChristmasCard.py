# ChristmasCard.py

import turtle
import random as r
import math
from TurtleToolbox import TurtleToolbox as TT

t = turtle.Turtle()
screen = turtle.Screen()

screenColor = "DeepSkyBlue3"

screen.register_shape("ChristmasPresent.gif")
screen.register_shape("Star.gif")
screen.register_shape("Sled.gif")
screen.register_shape("Moon.gif")
screen.register_shape("Stocking.gif")

t.speed(0)

# Draw Christmas Tree
def drawChristmasTree():
    TT.drawLine(t, 160, -175, 160, -250, 24, "SaddleBrown")

    TT.drawShapeInscribed(t, 160, -175, 3, 180, "SpringGreen", "SpringGreen")
    TT.drawShapeInscribed(t, 160, -125, 3, 120, "SpringGreen", "SpringGreen")
    TT.drawShapeInscribed(t, 160, -75, 3, 90, "SpringGreen", "SpringGreen")

    TT.drawStar(t, 160, -30, 5, 50, 25, "yellow", "yellow")

    TT.drawCircle(t, 150, -55, 15, "red")
    TT.drawCircle(t, 180, -65, 15, "red")
    TT.drawCircle(t, 180, -85, 15, "red")
    TT.drawCircle(t, 165, -120, 15, "red")
    TT.drawCircle(t, 200, -160, 15, "red")
    TT.drawCircle(t, 150, -200, 15, "red")


# Draw Present
def drawPresent():
    # TT.drawImage(t, -300, -200, "ChristmasPresent.gif")
    TT.drawCircle(t, -300, -165, 24, "yellow")
    TT.drawShapeInscribed(t, -300, -200, 4, 100, "red", "red")
    TT.drawLine(t, -300, -165, -300, -235, 8, "yellow")
    TT.drawLine(t, -335, -200, -265, -200, 8, "yellow")

# Draw Snowman
def drawSnowman():
    TT.drawLine(t, 0, -150, -75, -110, 5, "SaddleBrown")
    TT.drawLine(t, 0, -150,  75, -110, 5, "SaddleBrown")

    TT.drawCircle(t, 0, -200, 100, "white")
    TT.drawCircle(t, 0, -150, 75, "white")
    TT.drawCircle(t, 0, -100, 50, "white")

    TT.drawCircle(t, 10, -100, 10, "black")
    TT.drawCircle(t, -10, -100, 10, "black")
    TT.drawCircle(t, 0, -110, 10, "orange")

    TT.drawCircle(t, 0, -150, 10, "black")
    TT.drawCircle(t, 0, -170, 10, "black")
    TT.drawCircle(t, 0, -190, 10, "black")


# Draw Three Other Items
def drawOtherItems():
    TT.drawCircle(t, -250, 250, 100, "LightGoldenrod1")
    TT.drawCircle(t, -225, 250, 100, screenColor)

    TT.drawShapeInscribed(t, -100, 100, 4, 200, "red", "red")
    TT.drawShapeInscribed(t, -100, 200, 3, 200, "brown4", "brown4")

    TT.drawLine(t, 250, 225, 250, 275, 32, "red")
    TT.drawLine(t, 250, 225, 225, 200, 32, "red")
    TT.drawCircle(t, 250, 275, 40, "white")

    # TT.drawImage(t, 250, 250, "Stocking.gif")
    TT.drawImage(t, -200, -100, "Sled.gif")

# Draw Text
def drawText():
    turtle.color("white")
    TT.drawText(t, "Merry Christmas", 32, 0, 100, "center")


screen.bgcolor(screenColor)

drawOtherItems()
drawChristmasTree()
drawPresent()
drawSnowman()
drawText()

snowflakes = []

for i in range(20):
    flake = turtle.Turtle()
    flake.shape("turtle")
    flake.color("snow")

    size = r.randint(1, 2)
    flake.shapesize(size, size)
    flake.teleport(r.randint(-512, 512), r.randint(-512, 512))

    snowflakes.append(flake)

while(True):
    for flake in snowflakes:
        x, y = flake.pos()
        flake.teleport(x, y - 5)

        if y < -screen.window_height() / 2:
            flake.color("snow")

            flake.teleport(r.randint(math.floor(-screen.window_width() / 2), math.floor(screen.window_width() / 2)),
                           screen.window_height() / 2 + 50)
