# ChristmasCard.py

import turtle
import random as r
from TurtleToolbox import TurtleToolbox as TT

t = turtle.Turtle()
screen = turtle.Screen()

# Draw Christmas Tree
def drawChristmasTree():
    TT.anyShape(t, 3, 50, "green", "green")
    t.teleport(t.pos()[0], t.pos()[1] + 25)
    TT.anyShape(t, 3, 40, "green", "green")

# Draw Present
def drawPresent():
    pass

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

screen.mainloop()