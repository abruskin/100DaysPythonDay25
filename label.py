from turtle import Turtle
class Label(Turtle):
    def __init__(self, state, x, y):
        super().__init__()
        self.hideturtle()
        self.create_label(state, x, y)

    def create_label(self, state,x, y):
        self.hideturtle()
        self.penup()
        self.setpos(x,y)
        self.write(state)

