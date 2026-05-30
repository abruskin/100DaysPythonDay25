from turtle import Turtle
FONT = ('Arial', 36, 'bold')
class Errors(Turtle):
    def __init__(self):
        super().__init__()
        self.errors = 0
        self.max_errors = 5
        self.hideturtle()
        self.color("red")
        self.penup()
        self.setpos(230, 240)
        self.write(f"Errors: {self.errors}/{self.max_errors}", align='center', font=FONT)

    def increase_errors(self):
        self.errors +=1

    def update_error_count(self):
        self.clear()
        self.write(f"Errors: {self.errors}/{self.max_errors}", align='center', font=FONT)

    def result_loss(self):
        self.home()
        self.write(f"YOU LOST! YOU HAD TOO MANY ERRORS!", align='center', font=FONT)

    def set_max_errors(self, a):
        self.max_errors =a