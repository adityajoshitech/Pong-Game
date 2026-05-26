from turtle import Turtle

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.color("white")
        self.penup()
        self.x_cor=self.xcor()
        self.y_cor=self.ycor()
        self.upward=True
        self.right=True
        self.ball_speed=2

    def move(self):
        if self.y_cor>279:
            self.upward=not self.upward
        if self.y_cor<-279:
            self.upward= not self.upward
        if self.upward:
            self.y_cor+=self.ball_speed
        else:
            self.y_cor-=self.ball_speed
        if self.right:
            self.x_cor+=self.ball_speed
        else:
            self.x_cor-=self.ball_speed
        self.goto(self.x_cor, self.y_cor)

    def bounce(self):
        self.right=not self.right
    def reset_game(self):
        self.x_cor=0
        self.y_cor=0
        self.right=not self.right
        self.ball_speed=2