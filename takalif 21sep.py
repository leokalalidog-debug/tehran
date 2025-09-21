import turtle

t = turtle.Turtle()

def rgb(red, green, blue, x, y):
    t.color(red, green, blue)
    t.penup()
    t.speed(9)
    t.goto(x, y)
    t.pendown()
    t.begin_fill()
    for x in range(4):   
        t.forward(150)
        t.right(90)
    t.end_fill()


rgb(0,1,0, -150, 0)   
rgb(1,1,1, 0, 0)            
rgb(1,0,0, 150, 0)

import turtle

t = turtle.Turtle()

t.penup()
t.goto(70, -140)  
t.pendown()
t.color("black")
t.write("IRAN", align="center", font=("Arial", 80, "bold"))

turtle.done()


