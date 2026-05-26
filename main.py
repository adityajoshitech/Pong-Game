import time
from turtle import Screen
from paddle import Paddle
from ball import Ball
from scoreboard import Scoreboard

screen=Screen()
screen.setup(800,600)
screen.bgcolor("black")
screen.title("Pong")
screen.tracer(0)

l_paddle=Paddle((-350,0))
r_paddle=Paddle((350,0))

ball=Ball()

screen.listen()
screen.onkey(l_paddle.up,"w")
screen.onkey(l_paddle.down,"s")
screen.onkey(r_paddle.up,"Up")
screen.onkey(r_paddle.down,"Down")

scoreboard=Scoreboard()

game_on=True
while game_on:
    screen.update()
    ball.move()
    time.sleep(0.01)
    if ball.distance(r_paddle)<40 and ball.x_cor>330 or ball.distance(l_paddle)<40 and ball.x_cor<-330:
        ball.bounce()
        ball.ball_speed+=0.1
    if ball.xcor()>380:
        ball.reset_game()
        scoreboard.l_score+=1
    if ball.xcor()<-380:
        ball.reset_game()
        scoreboard.r_score+=1
    scoreboard.update_scoreboard()


screen.exitonclick()
