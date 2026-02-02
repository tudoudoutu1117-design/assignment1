import turtle 
import colorsys
# Create window to Display Pattern
screen = turtle.Screen()

# Setting Background color
screen.bgcolor("black")
# Speed of turtle to draw pattern
t = turtle.Turtle()
t.speed(0)
t.width(2)
h = 0
n = 200

# Loop for drawing Pattern
for i in range(60):
    c = colorsys.hsv_to_rgb(h,1,0.9)
    h += 1/n
    t.color(c)
    t.left(137)
    for j in range(6):
        t.forward(180)
        t.left(60)
turtle.done()
