from turtle import *

def draw_flower():
    speed(10)
    bgcolor("white")
    pensize(3)
    color("red","pink")

    penup()
    goto(0,-20)
    pendown()

    #draw petals
    begin_fill()
    for i in range(6):
        circle(120,120)
        left(120)
        circle(120,120)
        left(60)
    end_fill
    
    #draw flower center
    penup()
    goto(105,143)
    pendown()
    color("orange","yellow")
    begin_fill()
    circle(15)
    end_fill()
    
    #draw stem
    penup()
    goto(105,143)
    seth(-90)
    pendown()
    color("green")
    pensize(5)
    fd(500)
    
    hideturtle()
#call the function
draw_flower()    
done()
