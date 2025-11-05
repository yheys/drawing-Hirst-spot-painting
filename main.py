import random
import turtle as t
yhe=t.Turtle()
yhe.speed("fastest")
t.colormode(255)
colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (0, 255, 255), (255, 0, 255), (255, 165, 0), (128, 0, 128), (165, 42, 42), (128, 128, 128), (0, 0, 0), (0, 100, 0), (255, 215, 0), (192, 192, 192), (0, 128, 128), (128, 0, 0), (128, 128, 0), (0, 0, 128), (238, 130, 238), (255, 127, 80), (0, 255, 0), (75, 0, 130), (64, 224, 208)]
yhe.setheading(225)
yhe.hideturtle()
yhe.penup()
yhe.fd(400)
yhe.setheading(0)
def oneline():
    for _ in  range(10):
        yhe.dot(20, random.choice(colors))
        yhe.penup()
        yhe.fd(50)
for i in range(5):
    yhe.penup()
    yhe.fd(50)
    oneline()
    yhe.left(90)
    yhe.fd(50)
    yhe.left(90)
    yhe.penup()
    yhe.fd(50)
    oneline()
    yhe.right(90)
    yhe.fd(50)
    yhe.right(90)


















screen=t.Screen()
screen.exitonclick()