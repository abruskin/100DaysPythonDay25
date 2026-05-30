from turtle import Turtle
FONT = ('Arial', 36, 'bold')
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.max_score = 50
        self.current_score = 0
        self.hideturtle()
        self.penup()
        self.setpos(230, 280)
        self.write(f"Score: {self.current_score}/{self.max_score}", align='center', font=FONT )

    def increase_score(self):
        self.current_score +=1

    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.current_score}/{self.max_score}", align='center', font=FONT)

    def result_win(self):
        self.home()
        self.write("YOU WIN! YOU NAMED ALL 50 STATES!", align = 'center', font=FONT)

