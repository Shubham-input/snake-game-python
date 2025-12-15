from turtle import Turtle

ALIGNMENT ="center"
FONT = ("Courier", 24, "normal")
class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.current_score = 0
        self.hideturtle()
        self.color("white")
        self.goto(0, 270)
        self.update_scoreboard()

    def update_scoreboard(self):
        self.write(f"Score: {self.current_score}", False, ALIGNMENT, FONT)

    def game_over(self):
        self.goto(0,0)
        self.write("Game Over", align = ALIGNMENT, font = FONT)
