import turtle

turtle.Screen().colormode(255)
turtle.speed("slowest")
turtle.Screen().bgcolor(26, 162, 216)
turtle.shape("turtle")
turtle.pensize(2)
turtle.color("green")
for x in range(6):
    turtle.forward(100)
    turtle.left(60)
turtle.mainloop()
