import turtle

screen = turtle.Screen()
screen.title("Python turtle graphics")
screen.setup(800, 500)
screen.bgcolor("#63b8eb")  
t = turtle.Turtle()
t.speed(0)
t.pensize(2)


def draw_rect(x, y, width, height, fill_color):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.fillcolor(fill_color)
    t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.left(90)
        t.forward(height)
        t.left(90)
    t.end_fill()


def draw_window(x, y, size):
    draw_rect(x, y, size, size, "#4da6e7")
    t.penup()
    t.goto(x + size / 2, y)
    t.pendown()
    t.goto(x + size / 2, y + size)
    t.penup()
    t.goto(x, y + size / 2)
    t.pendown()
    t.goto(x + size, y + size / 2)


draw_rect(-400, -250, 800, 140, "#12a800")

draw_rect(-180, -110, 160, 140, "#e60000")

t.penup()
t.goto(-205, 30)
t.pendown()
t.fillcolor("#800018")
t.begin_fill()
t.goto(-100, 115)
t.goto(5, 30)
t.goto(-205, 30)
t.end_fill()

draw_rect(-85, -110, 38, 68, "#d8b48c")

draw_window(-155, -55, 48)

draw_window(-75, -20, 48)

sun_x, sun_y = 205, 130
sun_radius = 42

t.penup()
t.goto(sun_x, sun_y - sun_radius)
t.pendown()
t.fillcolor("#ffff00")
t.begin_fill()
t.circle(sun_radius)
t.end_fill()

t.pencolor("#e6e600")
t.pensize(3)
for angle in range(0, 360, 20):
    t.penup()
    t.goto(sun_x, sun_y)
    t.setheading(angle)
    t.forward(sun_radius + 8)
    t.pendown()
    t.forward(28)

t.hideturtle()
turtle.done()