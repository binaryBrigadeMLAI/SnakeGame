from turtle import Turtle

T = 0
class timet(Turtle):
    def __init__(self):
        super().__init__()
        self.t = T
        self.pu()
        self.goto(-160, 280)
        self.ht()
        self.pencolor("green")
        self.write(f"Timer: {self.t} seconds", align='right', font=('Courier', 8, 'bold'))
    def update(self):
        self.t += 0.1
        self.clear()
        self.write(f"Timer: {round(self.t, 0)} seconds", align='right', font=('Courier', 8, 'bold'))