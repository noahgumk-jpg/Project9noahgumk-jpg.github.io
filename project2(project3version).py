'''
Noah
I created a scene showing a sunny day with a bird on top of a tree looking 
down at a house with smoke coming out of its chimney. 

Project 3 Description: 
I refactored my code from project 2 so that the drawings I made before could be replicated anywhere on the screen by replacing set x and 
y coordinates with variables. For the house function definition, I also added a scale parameter for optionally changing the houses size. 
The scale parameter works by multiplying all of the house dimesnions by the set scale. 


'''


# loads the Turtle graphics module, which is a built-in library in Python
from builtins import range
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


def draw_bird(t, x, y):
    """Draw a bird positioned relative to the reference point (x, y)."""
    # Legs
    jump_to(t, x + 12, y)
    draw_rectangle(t, 2, 12, "black")
    jump_to(t, x + 22, y)
    draw_rectangle(t, 2, 12, "black")
    # Tail, body, and wing
    jump_to(t, x, y + 5)
    draw_rectangle(t, 10, 5, "red")
    jump_to(t, x + 4.5, y + 25)
    draw_square(t, 25, "red")
    jump_to(t, x + 2, y + 15)
    draw_rectangle(t, 20, 10, "red")
    # Head, beak, and eye
    jump_to(t, x + 30, y + 18)
    draw_circle(t, 12, "red")
    jump_to(t, x + 37, y + 20)
    draw_triangle(t, 10, "yellow")
    jump_to(t, x + 35, y + 25)
    draw_circle(t, 2, "black")


def draw_tree(t, x, y):
    """Draw a tree with the trunk's upper-left corner at (x, y)."""
    jump_to(t, x, y)
    draw_rectangle(t, 10, 70, "brown")
    jump_to(t, x + 5, y)
    draw_circle(t, 40, "lightgreen")


def draw_sun(t, x, y):
    """Draw a sun centered at (x, y), with two rays."""
    jump_to(t, x, y - 60)
    draw_circle(t, 60, "yellow")
    jump_to(t, x - 100, y - 50)
    draw_triangle(t, 40, "yellow")
    jump_to(t, x + 20, y - 70)
    draw_triangle(t, -40, "yellow")


def draw_cloud(t, x, y):
    """Draw a cloud with its main rectangle's upper-left corner at (x, y)."""
    jump_to(t, x, y)
    draw_rectangle(t, 100, 70, "white")
    jump_to(t, x - 15, y - 50)
    draw_square(t, 30, "white")
    jump_to(t, x + 70, y + 5)
    draw_rectangle(t, 35, 25, "white")


def draw_house(t, x, y, scale=1):
    """Draw a house with its upper-left corner at (x, y), optionally scaled."""
    # Chimney and roof
    jump_to(t, x + 5 * scale, y + 59 * scale)
    draw_rectangle(t, 10 * scale, 60 * scale, "black")
    jump_to(t, x + 25 * scale, y + 44 * scale)
    draw_polygon(t, 6, 50 * scale, "black")
    # House and windows
    jump_to(t, x, y)
    draw_square(t, 100 * scale, "tan")
    jump_to(t, x + 15 * scale, y - 21 * scale)
    draw_square(t, 15 * scale, "white")
    jump_to(t, x + 70 * scale, y - 21 * scale)
    draw_square(t, 15 * scale, "white")
    jump_to(t, x + 42.5 * scale, y - 21 * scale)
    draw_square(t, 15 * scale, "white")
    jump_to(t, x + 15 * scale, y - 51 * scale)
    draw_square(t, 15 * scale, "white")
    jump_to(t, x + 70 * scale, y - 51 * scale)
    draw_square(t, 15 * scale, "white")
    jump_to(t, x + 42.5 * scale, y - 51 * scale)
    draw_square(t, 15 * scale, "white")
    # Door
    jump_to(t, x + 50 * scale, y - 92 * scale)
    draw_circle(t, 7 * scale, "black")
    jump_to(t, x + 42.5 * scale, y - 85 * scale)
    draw_square(t, 15 * scale, "black")
    # Smoke
    jump_to(t, x + 10 * scale, y + 69 * scale)
    draw_circle(t, 8 * scale, "white")
    jump_to(t, x + 10 * scale, y + 89 * scale)
    draw_circle(t, 8 * scale, "white")
    jump_to(t, x + 10 * scale, y + 109 * scale)
    draw_circle(t, 8 * scale, "white")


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
    #drawing a bird
    draw_bird(t, -212, 65)
    draw_bird(t, 35, 40)
    #drawing some trees
    draw_tree(t, -200, -25)
    draw_tree(t, 50, -50)
    draw_tree(t, 200, -25)
    draw_tree(t, -300, -50)
    #drawing the sun
    draw_sun(t, 350, 330)
    #drawing a cloud
    draw_cloud(t, -100, 300)
    draw_cloud(t, 200, 250)
    draw_cloud(t, 0, 220)
    draw_cloud(t, -250, 200)
    #drawing a house
    draw_house(t, 75, -119)
    draw_house(t, -250, -150)
    draw_house(t, -100, -170, 0.85)
   
    
   

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()
  

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()