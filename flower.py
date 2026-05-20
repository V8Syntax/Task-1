import turtle

screen = turtle.Screen()
screen.bgcolor("white")

pen = turtle.Turtle()
pen.speed(10)
pen.width(2)

# Draw flower petals
pen.color("red")

for _ in range(36):
    pen.circle(100, 60)
    pen.left(120)
    pen.circle(100, 60)
    pen.left(10)

# Draw flower center
pen.penup()
pen.goto(0, -20)
pen.pendown()
pen.color("yellow")
pen.begin_fill()
pen.circle(20)
pen.end_fill()

# Draw stem
pen.penup()
pen.goto(0, -20)
pen.setheading(-90)
pen.pendown()
pen.color("green")
pen.width(5)
pen.forward(200)

pen.hideturtle()

turtle.done()