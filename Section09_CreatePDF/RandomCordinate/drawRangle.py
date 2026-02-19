import turtle
from random import randint

# If you have myturle in gui.py, keep this import.
# Otherwise you can create it here.
# from gui import myturle


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, rectangle):
        return (rectangle.point1.x < self.x < rectangle.point2.x and
                rectangle.point1.y < self.y < rectangle.point2.y)


class Rectangle:
    def __init__(self, point1, point2):
        # Make sure point1 is bottom-left and point2 is top-right
        x1, y1 = point1.x, point1.y
        x2, y2 = point2.x, point2.y

        self.point1 = Point(min(x1, x2), min(y1, y2))
        self.point2 = Point(max(x1, x2), max(y1, y2))

    def area(self):
        return (self.point2.x - self.point1.x) * (self.point2.y - self.point1.y)


class GuiRectangle(Rectangle):
    def draw(self, canvas):
        # Optional: clear previous drawings (remove if you want to keep all rectangles)
        # canvas.clear()

        width = self.point2.x - self.point1.x
        height = self.point2.y - self.point1.y

        canvas.penup()
        canvas.goto(self.point1.x, self.point1.y)

        # IMPORTANT: reset direction so it always draws correctly
        canvas.setheading(0)

        canvas.pendown()
        canvas.forward(width)
        canvas.left(90)
        canvas.forward(height)
        canvas.left(90)
        canvas.forward(width)
        canvas.left(90)
        canvas.forward(height)

        canvas.penup()


class GuiPoint(Point):
    def draw(self, canvas, size=5, color="red"):
        canvas.penup()
        canvas.goto(self.x, self.y)
        canvas.pendown()
        canvas.dot(size, color)
        canvas.penup()


p1 = Point(randint(0, 400), randint(0, 400))
p2 = Point(randint(10, 400), randint(10, 400))

rectangle = GuiRectangle(p1, p2)


# Print rectangle coordinates
print("Rectangle Coordinates: ",
      rectangle.point1.x, ",",
      rectangle.point1.y, "and",
      rectangle.point2.x, ",",
      rectangle.point2.y)

# Get point and area from user
user_point = GuiPoint(float(input("Guess x: ")), float(input("Guess y: ")))
user_area = float(input("Guess rectangle area: "))

# Print out the game result
print("Your point was inside rectangle: ", user_point.falls_in_rectangle(rectangle))
print("Your area was off by: ", rectangle.area() - user_area)

myturle = turtle.Turtle()
# myturle.speed(0)  # fast drawing
rectangle.draw(canvas=myturle)
user_point.draw(canvas=myturle)

turtle.done()
