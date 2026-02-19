import turtle

myturle = turtle.Turtle()

# remove line go
myturle.penup()
myturle.goto(50,75) #go to the point

# Show the line back
myturle.pendown()
myturle.forward(distance=100)
myturle.left(90)
myturle.forward(200)

myturle.left(90)
myturle.forward(100)

myturle.left(90)
myturle.forward(200)


turtle.done()