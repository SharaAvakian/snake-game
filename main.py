from Snake import *

screen = Screen()
screen.bgcolor("blue")
screen.setup(width=600, height=600)
screen.tracer(0)

snake = Snake(screen)

screen.listen()

screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

screen.exitonclick()
