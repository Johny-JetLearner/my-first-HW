import pgzrun
WIDTH = 444
HEIGHT = 444
def draw():
    rect1 = Rect(60, 60, 40, 40)
    screen.draw.rect(rect1, "white")
    screen.draw.circle((120, 80), 20, "white")
    rect2 = Rect(180, 60, 40, 40)
    screen.draw.rect(rect2, "white")
    screen.draw.circle((240, 80), 20, "white")
    rect3 = Rect(300, 60, 40, 40)
    screen.draw.rect(rect3, "white")
pgzrun.go()