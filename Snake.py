from turtle import Turtle, Screen
import time
STARTING_POSITIONS = [(0,0),(-20,0),(-40,0)]
MOVE_DISTANCE = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake():
    def __init__(self,screen):
        self.segments = []
        self.create_snake()

        self.screen = screen
        self.head = self.segments[0]

    def create_snake(self):
        self.XC = 0
        for i in range(3):
            segment = Turtle()
            segment.shape("square")
            segment.color("white")
            segment.penup()
            segment.goto(self.XC, 0)
            self.segments.append(segment)
            self.XC += 20

    def move(self):


        for seg_hum in range(len(self.segments) - 1, 0, -1):
            new_x = self.segments[seg_hum - 1].xcor()
            new_y = self.segments[seg_hum - 1].ycor()
            self.segments[seg_hum].goto(new_x, new_y)
        self.segments[0].forward(MOVE_DISTANCE)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
