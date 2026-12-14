# Squares.py

import turtle

screen = turtle.Screen()
tortoise = turtle.Turtle()


screen.bgcolor("black")
tortoise.shape("turtle")

tortoise.pencolor("green")
tortoise.pensize("8")

for i in range(4):
    tortoise.forward(100)
    tortoise.left(90)

tortoise.pencolor("yellow")

for i in range(4):
    tortoise.forward(100)
    tortoise.right(90)

tortoise.pencolor("red")

for i in range(4):
    tortoise.back(100)
    tortoise.right(90)

tortoise.pencolor("blue")

for i in range(4):
    tortoise.back(100)
    tortoise.left(90)

# Mainloop will keep the window open
screen.mainloop()
