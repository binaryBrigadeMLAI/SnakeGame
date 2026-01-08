from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt", "r") as file:
            self.high_score = int(file.read())
        self.pencolor("yellow")
        self.ht()
        self.pu()
        self.left(90)
        self.forward(270)
        self.write(f"Score: {self.score}   High Score: {self.high_score}", align="center", font=('Courier', 15, 'bold'))
    def score_increase(self):
        self.score += 1
        self.update()
    def update(self):
        self.clear()
        self.write(f"Score: {self.score}   High Score: {self.high_score}", align="center", font=('Courier', 15, 'bold'))

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data.txt", "w") as file:
                file.write(f"{self.high_score}")
        self.score = 0
        self.update()

    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write(f"GAME OVER!!!", align="center", font=('Courier', 15, 'bold'))

