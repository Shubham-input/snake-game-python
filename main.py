import time

from snake import Snake
from turtle import Screen
from food import Food
from score import Score

screen = Screen()
screen.setup(600,600)
screen.tracer(0) #stops updating the screen
screen.bgcolor("black")
screen.title("Snake Game")

snake = Snake()
food = Food()
score = Score()
screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right, "Right")

game_on = True

while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()

    if snake.head.distance(food) < 15:
        score.current_score += 1
        score.clear()
        score.update_scoreboard()
        food.refresh()
        snake.extend()

    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        game_on = False
        score.game_over()

    for segment in snake.segments[1:]:
        if snake.head.distance(segment) < 10:
            game_on = False
            score.game_over()





















screen.exitonclick()