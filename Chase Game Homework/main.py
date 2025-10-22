
import pgzrun
import random

HEIGHT = 300
WIDTH = 500

message = ""

nyancat = Actor("nyancat")
nyancat.pos = (250,150)
nyandog = Actor("nyandog")
nyandog.pos = (50,50)

def draw():
    screen.fill("dark blue")
    nyancat.draw()
    nyandog.draw()
    screen.draw.text(message,(0,0),color = "brown" , fontsize = 20 )

def update():
    global message
    if keyboard.a:
         nyandog.x -=20
    if keyboard.s:
        nyandog.y +=20
    if keyboard.d:
        nyandog.x +=20
    if keyboard.w:
        nyandog.y -=20
    if nyandog.colliderect(nyancat):
        message = "yummy"
        auto_pos()

def on_mouse_down(pos):
    global message
    if nyancat.collidepoint(pos):
        message = "yummy"
        
        auto_pos()


def auto_pos():
    nyancat.y = random.randint(1,250)
    nyancat.x = random.randint(1,450)
    
pgzrun.go()