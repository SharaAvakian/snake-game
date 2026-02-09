from turtle import Turtle
import random

class Food(Turtle) :
    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.color('red')
        self.penup()
        self.speed("fastest")
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        random_x = random.randint(-320, 320)
        random_y = random.randint(-320, 320)
        self.goto(random_x, random_y)
        