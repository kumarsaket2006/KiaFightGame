import turtle as T, time

s = T.Screen(); s.setup(650, 500); s.bgcolor("black"); s.tracer(0)
bg, t = T.Turtle(), T.Turtle()
for x in (bg, t): x.ht(); x.up()

# Compass Aura (drawn once on bg)
bg.goto(0, 120); bg.color("dodgerblue"); bg.pensize(2)
for a in range(0, 360, 30): bg.seth(a); bg.pd(); bg.fd(95); bg.bk(95); bg.up()
bg.goto(0, 80); bg.pd(); bg.circle(40)

hx, bx, bd, c, ax, ay, sx, sy, hp = 0, 0, 3, 1, 0, 130, 0, -999, 15
g = globals()
s.listen()
s.onkeypress(lambda: g.update(hx=max(-250, hx - 40)), "Left")
s.onkeypress(lambda: g.update(hx=min(250, hx + 40)), "Right")
s.onkey(lambda: g.update(c=1 - c), "g")
s.onkey(lambda: g.update(sx=hx, sy=-130) if sy < -200 else 0, "space")

def draw(x, y, sz=0, col="", w=1, h=1):
    t.goto(x, y); t.color(col)
    if sz: t.dot(sz)
    else: t.shape("square"); t.shapesize(w, h); t.stamp()

while hp > 0:
    t.clear()
    bx += bd
    if abs(bx) > 220: bd *= -1

    # Akaza
    for y, sz, col in [(145, 36, "hotpink"), (138, 28, "lavenderblush")]: draw(bx, y, sz, col)
    for dx in (-6, 6): draw(bx + dx, 140, 6, "gold")
    draw(bx, 110, 0, "deeppink", 1.2, 1.4)

    # Player (c=1 is Tanjiro, c=0 is Giyu)
    draw(hx, -145, 30, "darkred" if c else "black")
    draw(hx, -150, 24, "peachpuff")
    draw(hx - 7, -172, 0, "mediumseagreen" if c else "firebrick", 1.1, .6)
    draw(hx + 7, -172, 0, "black" if c else "goldenrod", 1.1, .6)

    # Akaza Attack
    ay -= 4
    if ay < -220: ax, ay = bx, 120
    for sz, col in [(22, "deepskyblue"), (12, "white")]: draw(ax, ay, sz, col)

    # Player Slash
    if sy > -200:
        sy += 8
        draw(sx, sy, 0, "orangered" if c else "cyan", .4, 2.5)
        if abs(sx - bx) < 40 and abs(sy - 135) < 30: hp -= 1; sy = -999
        elif sy > 240: sy = -999

    if abs(ax - hx) < 30 and -175 < ay < -130:
        s.title("Akaza's Destructive Death Hit You! Game Over!"); break

    s.update(); time.sleep(0.015)
    s.title(f"{'Tanjiro' if c else 'Giyu'} vs AKAZA | HP: {hp}/15 | Space: Slash | G: Switch")
else:
    s.title(f"VICTORY! {'Tanjiro' if c else 'Giyu'} Defeated Upper Rank Three Akaza!")
