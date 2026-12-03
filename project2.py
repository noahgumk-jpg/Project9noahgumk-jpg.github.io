'''
Noah
I created a scene showing a sunny day with a bird on top of a tree looking 
down at a house with smoke coming out of its chimney. 

'''


# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.left(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()
    
    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)  # Reset the angle for the next segment
    
    # Reset to original heading
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()
        
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()


#YOU MUST add function calls in this draw_scence function defintion
# to create your scence (No statements outside of function definiions)
def draw_scene(t):
    """Draw a colorful scene with various shapes"""
    # Set background color
    screen = t.getscreen()
    screen.bgcolor("skyblue")
    #drawing grassy ground
    jump_to(t, -360, 0)
    draw_rectangle(t, 710, 400, "green")
     #1 drawing a bird
     #step 1: legs
    jump_to(t, -200, 65)
    draw_rectangle(t, 2, 12, "black")
    jump_to(t, -190, 65)
    draw_rectangle(t, 2, 12, "black")
    #step 2: torso with tail and wing
    jump_to(t, -212, 70)
    draw_rectangle(t, 10, 5, "red")
    jump_to(t, -207.5, 90)
    draw_square(t, 25, "red")
    jump_to(t, -210, 80)
    draw_rectangle(t, 20, 10, "red")
    #step 3: head
    jump_to(t, -182, 83)
    draw_circle(t, 12, "red")
    jump_to(t, -175, 85)
    draw_triangle(t, 10, "yellow")
    jump_to(t, -177, 90)
    draw_circle(t, 2, "black")
    #2 drawing a tree
    jump_to(t, -200, -25)
    draw_rectangle(t, 10, 70, "brown")
    jump_to(t, -195, -25)
    draw_circle(t, 40, "lightgreen")
    #3 drawing the sun
    jump_to(t, 350, 270)
    draw_circle(t, 60, "yellow")
    jump_to(t, 250, 280)
    draw_triangle(t, 40, "yellow")
    jump_to(t, 370, 260)
    draw_triangle(t, -40, "yellow")
    #4 drawing a cloud
    jump_to(t, -100, 300)
    draw_rectangle(t, 100, 70, "white")
    jump_to(t, -115, 250)
    draw_square(t, 30, "white")
    jump_to(t, -30, 305)
    draw_rectangle(t, 35, 25, "white")
    #5 drawing a house
    #step 1: chimney and roof
    jump_to(t, 80, -60)
    draw_rectangle(t, 10, 60, "black")
    jump_to(t, 100, -75)
    draw_polygon(t, 6, 50, "black")
    #step 2: house and windows
    jump_to(t, 75, -119)
    draw_square(t, 100, "tan")
    jump_to(t, 90, -140)
    draw_square(t, 15, "white")
    jump_to(t, 145, -140)
    draw_square(t, 15, "white")
    jump_to(t, 117.5, -140)
    draw_square(t, 15, "white")
    jump_to(t, 90, -170)
    draw_square(t, 15, "white")
    jump_to(t, 145, -170)
    draw_square(t, 15, "white")
    jump_to(t, 117.5, -170)
    draw_square(t, 15, "white")
    #step 3: door
    jump_to(t, 125, -211)
    draw_circle(t, 7, "black")
    jump_to(t, 117.5, -204)
    draw_square(t, 15, "black")
    #step 4: smoke
    jump_to(t, 85, -50)
    draw_circle(t, 8, "white")
    jump_to(t, 85, -30)
    draw_circle(t, 8, "white")
    jump_to(t, 85, -10)
    draw_circle(t, 8, "white")
    jump_to(t, 500, 500)
   





    

   
    
    
    

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()
    draw_rectangle()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()