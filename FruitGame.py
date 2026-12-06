import turtle, random, time

s = turtle.Screen()
s.setup(600, 500)
s.bgcolor("deepskyblue")
s.tracer(0)

# --- 1. DRAW REALISTIC SCENERY (Sun, Clouds, Grass) ---
art = turtle.Turtle()
art.hideturtle()
art.penup()

# Glowing Sun
art.goto(210, 160)
art.dot(95, "gold")
art.dot(75, "yellow")

# Fluffy Clouds
for cx, cy in [(-180, 170), (-155, 180), (-130, 170), (30, 140), (55, 150), (80, 140)]:
    art.goto(cx, cy)
    art.dot(45, "white")

# Two-tone Grass
art.goto(-300, -250)
art.color("forestgreen")
art.begin_fill()
for _ in range(2):
    art.forward(600); art.left(90); art.forward(80); art.left(90)
art.end_fill()

art.goto(-300, -180)
art.color("limegreen")
art.begin_fill()
for _ in range(2):
    art.forward(600); art.left(90); art.forward(15); art.left(90)
art.end_fill()

# --- 2. DRAW REALISTIC WOVEN BASKET ---
b = turtle.Turtle()
b.hideturtle()
b.penup()
bx = 0

def draw_basket():
    b.clear()
    # Main basket body
    b.goto(bx - 45, -155)
    b.color("saddlebrown", "peru")
    b.begin_fill()
    for _ in range(2):
        b.forward(90); b.right(90); b.forward(32); b.right(90)
    b.end_fill()
    # Thick woven rim at the top
    b.goto(bx - 50, -150)
    b.color("saddlebrown", "sienna")
    b.begin_fill()
    for _ in range(2):
        b.forward(100); b.right(90); b.forward(8); b.right(90)
    b.end_fill()

# --- 3. DRAW REALISTIC SHINY APPLE ---
f = turtle.Turtle()
f.hideturtle()
f.penup()
fx, fy = random.randint(-230, 230), 210

def draw_apple():
    f.clear()
    # Shadow & red apple body
    f.goto(fx, fy)
    f.dot(34, "darkred")
    f.goto(fx - 2, fy + 2)
    f.dot(28, "crimson")
    # Shiny white light reflection
    f.goto(fx - 7, fy + 7)
    f.dot(7, "mistyrose")
    # Brown stem & green leaf
    f.goto(fx, fy + 16)
    f.color("saddlebrown")
    f.pensize(3)
    f.pendown()
    f.goto(fx + 3, fy + 24)
    f.penup()
    f.goto(fx + 7, fy + 21)
    f.dot(10, "forestgreen")

# Controls
def left():
    global bx
    if bx > -230: bx -= 35

def right():
    global bx
    if bx < 230: bx += 35

s.listen()
s.onkeypress(left, "Left")
s.onkeypress(right, "Right")

# --- 4. MAIN GAME LOOP ---
score, lives = 0, 3
while lives > 0:
    draw_basket()
    draw_apple()
    s.update()
    time.sleep(0.01)
    fy -= 2

    # Check catch
    if abs(fx - bx) < 50 and -175 < fy < -140:
        score += 1
        fx, fy = random.randint(-230, 230), 210
    # Check miss
    elif fy < -210:
        lives -= 1
        fx, fy = random.randint(-230, 230), 210

    s.title(f"Score: {score} | Lives: {lives}")

s.title(f"Game Over! Final Score: {score}")
