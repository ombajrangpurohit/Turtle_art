import turtle
import random
import colorsys

# Set up the screen
screen = turtle.Screen()
screen.bgcolor('black')
screen.title('Amazing Turtle Art')
screen.setup(800, 800)
screen.tracer(0)

# Create and setup the turtle
t = turtle.Turtle()
t.speed(5)
t.hideturtle()
t.pensize(2)

# Function to create gradient colors
def get_color(hue):
    return colorsys.hsv_to_rgb(hue, 1, 1)

# Main drawing function
def draw_pattern():
    # Number of circles in the pattern
    num_circles = 36
    
    for i in range(num_circles):
        # Set color based on position in the pattern
        color = get_color(i/num_circles)
        t.pencolor(color)
        
        # Draw a complex circular pattern
        for j in range(6):
            t.circle(100 + j*20, 90)
            t.left(90)
            t.circle(100 + j*20, 90)
            t.left(10)
            
        t.left(10)
        screen.update()

# Start drawing
t.penup()
t.goto(0, -100)
t.pendown()

# Create multiple layers
for _ in range(3):
    draw_pattern()
    t.left(120)

screen.update()
screen.exitonclick()