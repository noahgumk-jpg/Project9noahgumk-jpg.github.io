'''
Noah Gumke
Project 1
CS110  2026
'''
from turtle import (
    bgcolor,
    begin_fill,
    circle,
    color,
    done,
    end_fill,
    forward,
    goto,
    hideturtle,
    left,
    pendown,
    penup,
    right,
    speed,
)
# Variables for settings
background_color = "blue"
drawing_speed = 15
circle_size = 25
shape_size = 150
# Set up the screen
bgcolor(background_color)
speed(drawing_speed)
# Variable to choose what to draw
# Change x to take out certain shapes (3 or higher is for the intended image)
x=3
person=True
draw_lake = True
draw_circle = True
draw_triangle = True
draw_square = True
draw_pentagon = True  # Change to True to draw it
draw_star = True
# Shape 1: House Trinagle
if draw_triangle:
    penup()
    goto(0, 150)
    pendown()
    color("black")
    begin_fill()
    for i in range(3):
        forward(150)
        left(120)
    end_fill()
# Shape 2: Green Square
if draw_square:
    penup()
    goto(0, 0)
    pendown()
    color("tan")
    begin_fill()
    for i in range(4):
        forward(shape_size)
        left(90)
    end_fill()
# Shape 3: Window 1
if draw_square:
    penup()
    goto(25, 90)
    pendown()
    color("white")
    begin_fill()
    for i in range(4):
        forward(25)
        left(90)
    end_fill()

# Shape 4: Grass
if draw_square:
    penup()
    goto(-400, 0)
    pendown()
    color("green")
    begin_fill()
    for i in range(4):
        forward(1000)
        right(90)
    end_fill()

    # Shape 5: Window 2
if draw_square:
    penup()
    goto(100, 90)
    pendown()
    color("white")
    begin_fill()
    for i in range(4):
        forward(25)
        left(90)
    end_fill()

    # Shape 6: Door Rectangle
if draw_square:
    penup()
    goto(50, 0)
    pendown()
    color("brown")
    begin_fill()
    for i in range(2):
        forward(50)
        left(90)
        forward(65)
        left(90)
    end_fill()


# Shape 7: Car Rectangle 1
if x>1:
    penup()
    goto(-50,-170)
    pendown()
    color("red")
    begin_fill()
    for i in range(2):
        forward(100)
        left(90)
        forward(15)
        left(90)
    end_fill()
    
# Shape 8: Car Triangle
if x>0:
    penup()
    goto(-20,-155)
    pendown()
    color("white")
    begin_fill()
    for i in range(3):
        left(120)
        forward(30)
    end_fill()


# Shape 9: Car Rectangle
if draw_square:
    penup()
    goto(50,-129)
    pendown()
    color("red")
    begin_fill()
    for i in range(2):
        left(-90)
        forward(30)
        left(-90)
        forward(85)
    end_fill()

# Shape 10: Tree Trunk
if draw_square:
    penup()
    goto(-270, -50)
    pendown()
    color("brown")
    begin_fill()
    for i in range(2):
        forward(25)
        left(90)
        forward(100)
        left(90)
    end_fill()


# Shape 11: Tree Top
if draw_triangle:
    penup()
    goto(-307, 50)
    pendown()
    color("green")
    begin_fill()
    for i in range(3):
        forward(100)
        left(120)
    end_fill()


# Shape 12: Pentagon For Star1
if draw_pentagon:
    penup()
    goto(-280, 300)
    pendown()
    color("yellow")
    begin_fill()

    for i in range(5):
        forward(11.5)
        left(-72)
    end_fill()


# Shape 13: Star1
if draw_star:
    penup()
    goto(-300, 300)
    pendown()
    color("yellow")
    begin_fill()
    for i in range(5):
        forward(50)
        right(144)
    end_fill()

# Shape 14: Pentagon For Star2
if draw_pentagon:
    penup()
    goto(220, 250)
    pendown()
    color("yellow")
    begin_fill()

    for i in range(5):
        forward(11.5)
        left(-72)
    end_fill()
    
# Shape 15: Star2
if draw_star:
    penup()
    goto(200, 250)
    pendown()
    color("yellow")
    begin_fill()
    for i in range(5):
        forward(50)
        right(144)
    end_fill()


#Shape 16: Top of Door Circle
if draw_circle:
    penup()
    goto(75, 40)
    pendown()
    color("brown")
    begin_fill()
    circle(circle_size)
    end_fill()

#Shape 17: Moon
if draw_circle:
    penup()
    goto(300, 280)
    pendown()
    color("yellow")
    begin_fill()
    circle(circle_size)
    end_fill()

#Shape 18: Tire1
if x>2:
    penup()
    goto(-50,-200)
    pendown()
    color("black")
    begin_fill()
    circle(20)
    end_fill()

#Shape 19: Tire2
if x>2:
    penup()
    goto(50,-200)
    pendown()
    color("black")
    begin_fill()
    circle(20)
    end_fill()

    
# Shape 20: Person
if person:
    penup()
    goto(150,-150)
    pendown()
    color("black")
    # Legs
    begin_fill()
    right(60)
    forward(40)
    forward(-40)
    right(60)
    forward(40)
    # Torso
    forward(-40)
    right(150)
    forward(55)
    forward(-15)
    #Arms
    left(150)
    forward(35)
    forward(-35)
    left(60)
    forward(35)
    forward(-35)
    left(150)
    #Head
    forward(15)
    right(90)
    circle(10)
    end_fill()
 
    
# Shape 21: Moon Cover
if draw_circle:
    penup()
    goto(285, 285)
    pendown()
    color("blue")
    begin_fill()
    circle(circle_size)
    end_fill()

    # Hide the turtle
hideturtle()
done()