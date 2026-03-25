from turtle import *

from random import randint

t = Turtle()

def desenha_plano():
    t.pu()
    t.goto(-300, 0)
    t.pd()
    t.fd(600)
    t.stamp()
    t.pu()
    t.goto(0, -300)
    t.pd()
    t.lt(90)
    t.fd(600)
    t.stamp()

desenha_plano()



def desenha_triangulo(x,y,tamanho,color):
    t.pu()
    t.seth(0)
    t.goto(75, 150)
    t.pd()
    t.begin_fill()
    t.fillcolor(color)
    for _ in range(3):
       t.fd(100)
       t.lt(120)
    t.end_fill()

color = textinput("Escolhar a cor", "Digite a cor desejada:")
x= randint(100, 300)
y= randint(100, 300)
desenha_triangulo(x,y,100,color)


def desenha_paralelogramo(x,y,tamanho,color):
    t.pu()
    t.seth(0)
    t.goto(-250, 150)
    t.pd()
    t.begin_fill()
    t.fillcolor(color)
    for _ in range(2):
       t.fd(150) 
       t.lt(60)
       t.fd(80)
       t.lt(120)
    t.end_fill()

color = textinput("Escolhar a cor", "Digite a cor desejada:")
x = randint(100, 300)
y = randint(100, 300)
desenha_paralelogramo(x,y,100,color)


def desenha_octogono(x,y,tamanho,color):
    t.pu()
    t.seth(0)
    t.goto(-225, -75)
    t.pd()
    t.begin_fill()
    t.fillcolor(color)
    for _ in range(8):
       t.fd(75)
       t.rt(45)
    t.end_fill()

color = textinput("Escolhar a cor", "Digite a cor desejada:")
x = randint(100, 300)
y = randint(100, 300)
desenha_octogono(x,y,100,color)


def desenha_hexagono(x,y,tamanho,color):
    t.pu()
    t.seth(0)
    t.goto(125, -250)
    t.pd()
    t.begin_fill()
    t.fillcolor(color)
    for _ in range(6):
       t.fd(100)
       t.lt(60)
    t.end_fill()  

color = textinput("Escolhar a cor", "Digite a cor desejada:")
x = randint(100, 300)
y = randint(100, 300)
desenha_hexagono(x,y,100,color)





  



mainloop()