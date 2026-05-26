from turtle import Turtle

class Paddle(Turtle):
    def __init__(self,coordinates):
        """Takes a tuple of (x,y) coordinates"""
        super().__init__()
        self.make_paddle(coordinates)

    def make_paddle(self,coordinates):
        self.shape("square")
        self.penup()
        self.color("white")
        self.shapesize(stretch_len=1, stretch_wid=5)
        self.goto(coordinates)

    def up(self):
        x_cor = self.xcor()
        y_cor = self.ycor() + 50
        self.goto(x_cor, y_cor)

    def down(self):
        x_cor = self.xcor()
        y_cor = self.ycor() - 50
        self.goto(x_cor, y_cor)