from myfunctions import *
turtle.bgcolor("black")
bob.speed(0)

bob.pencolor("cyan")

def jump(x,y):
  bob.penup()
  bob.goto(x,y)
  bob.pendown()

jump(-300,0)

for times in range(10):
         bob.forward(350)
         bob.left(200)
for times in range(10):
         bob.forward(-350)
         bob.left(-200)

def jump(x,y):
  bob.penup()
  bob.goto(x,y)
  bob.pendown()

jump(-300,0)

for times in range(10):
         bob.pendown(-350)
         bob.left(200)

