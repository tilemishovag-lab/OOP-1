import math
import turtle

screen = turtle.Screen()
screen.title("BUSKET_ORBIT")
screen.setup(820, 500)
screen.bgcolor("#0e132b")
screen.tracer(0)

t = turtle.Turtle()
t.speed(0)
t.pensize(2)
t.hideturtle()

orbiter = turtle.Turtle()
orbiter.speed(0)
orbiter.hideturtle()

def circle(drawer, x, y, r, fill, border=None):
    drawer.penup()
    drawer.goto(x, y - r)
    drawer.pendown()
    drawer.fillcolor(fill)
    drawer.pencolor(border if border else fill)
    drawer.begin_fill()
    drawer.circle(r)
    drawer.end_fill()

def apple(drawer, x, y, r, main, shade, hi):
    circle(drawer, x - r * 0.34, y, r * 0.74, main, shade)
    circle(drawer, x + r * 0.34, y, r * 0.74, main, shade)
    circle(drawer, x - r * 0.45, y + r * 0.32, r * 0.16, hi, hi)
    drawer.penup()
    drawer.goto(x, y + r * 0.62)
    drawer.pendown()
    drawer.pencolor("#7a4922")
    drawer.pensize(3)
    drawer.goto(x + r * 0.15, y + r * 1.1)
    circle(drawer, x + r * 0.38, y + r * 0.95, r * 0.18, "#63d457", "#388e32")

stars = [
    (-340, 175, 2, "#9bbcff"), (-230, -155, 2, "#ffe270"), (-95, 190, 3, "#ffffff"),
    (105, 180, 2, "#a8f5b0"), (265, 170, 3, "#ff9aa2"), (340, -140, 2, "#9bbcff"),
    (-315, -25, 2, "#ffd84d"), (315, 25, 3, "#ffffff"), (0, 205, 2, "#c58af9"),
]
for sx, sy, sr, col in stars:
    circle(t, sx, sy, sr, col, col)

orbit_cx, orbit_cy, orbit_r = 0, 10, 155
circle(t, orbit_cx, orbit_cy, orbit_r, "#0e132b", "#6482e0")
circle(t, orbit_cx, orbit_cy, orbit_r - 3, "#0e132b", "#0e132b")

t.penup()
t.goto(-68, 22)
t.pendown()
t.pencolor("#9e5b28")
t.pensize(5)
t.setheading(65)
t.circle(-75, 130)
t.setheading(0)

apple(t, -52, 34, 25, "#4cd15b", "#248230", "#b8ffbe")
circle(t, -58, 36, 2.5, "#143818", "#143818")
circle(t, -46, 36, 2.5, "#143818", "#143818")
circle(t, -63, 30, 3.5, "#ff8fab", "#ff8fab")
circle(t, -41, 30, 3.5, "#ff8fab", "#ff8fab")

apple(t, 52, 34, 25, "#4cd15b", "#248230", "#b8ffbe")
circle(t, 46, 36, 2.5, "#143818", "#143818")
circle(t, 58, 36, 2.5, "#143818", "#143818")
circle(t, 41, 30, 3.5, "#ff8fab", "#ff8fab")
circle(t, 63, 30, 3.5, "#ff8fab", "#ff8fab")

apple(t, 0, 46, 27, "#e6343a", "#8f1219", "#ff9e9e")
t.pencolor("#260306")
t.pensize(3)
t.penup()
t.goto(-16, 56)
t.pendown()
t.goto(-4, 48)
t.penup()
t.goto(16, 56)
t.pendown()
t.goto(4, 48)
circle(t, -7, 45, 2.5, "#1a0000", "#1a0000")
circle(t, 7, 45, 2.5, "#1a0000", "#1a0000")

apple(t, -26, 24, 21, "#4cd15b", "#248230", "#b8ffbe")
apple(t, 26, 24, 21, "#ff6b6b", "#a81c24", "#ffb3b3")

t.penup()
t.goto(-88, 20)
t.pendown()
t.fillcolor("#cf8444")
t.pencolor("#733e16")
t.pensize(3)
t.begin_fill()
t.goto(88, 20)
t.goto(64, -52)
t.goto(-64, -52)
t.goto(-88, 20)
t.end_fill()

t.penup()
t.goto(-94, 28)
t.pendown()
t.fillcolor("#e39b59")
t.begin_fill()
for _ in range(2):
    t.forward(188)
    t.right(90)
    t.forward(12)
    t.right(90)
t.end_fill()

t.pencolor("#9e5b28")
t.pensize(2)
for y_pos in (4, -14, -32):
    t.penup()
    t.goto(-74, y_pos)
    t.pendown()
    t.goto(74, y_pos)

circle(t, -11, -14, 9, "#ff758f", "#c9184a")
circle(t, 11, -14, 9, "#ff758f", "#c9184a")
circle(t, 0, -14, 6, "#ff4d6d", "#c9184a")

t.penup()
t.goto(0, -200)
t.pencolor("#ffd84d")
t.write("BASKET_ORBIT", align="center", font=("Comic Sans MS", 33, "bold"))

angle = 0.0

def animate():
    global angle
    orbiter.clear()

    ax = orbit_cx + math.cos(angle) * orbit_r
    ay = orbit_cy + math.sin(angle) * orbit_r
    apple(orbiter, ax, ay, 16, "#ff595e", "#9e1920", "#ffb3b6")

    sx = orbit_cx + math.cos(angle + math.pi) * orbit_r
    sy = orbit_cy + math.sin(angle + math.pi) * orbit_r
    apple(orbiter, sx, sy, 15, "#59ff61", "#199e50", "#c5ffb3")

    screen.update()
    angle = (angle + 0.04) % (2 * math.pi)
    screen.ontimer(animate, 25)

animate()
turtle.done()