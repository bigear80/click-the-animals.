import pgzrun
from random import randint
score = 0
TITLE='clicktheanimalsgame'
WIDTH=500
HEIGHT = 500
flagM = 0
message = ""
horse = Actor('horse')
tiger = Actor('tiger')
panda = Actor('panda')
lion = Actor('lion')
monkey = Actor('monkey')
def draw():
    screen.clear()
    screen.fill(color = 'blue')
    horse.draw()
    tiger.draw()
    panda.draw()
    lion.draw()
    monkey.draw()
    screen.draw.text(f"score={score}", (50,50))
def randomXY():
    horse.x = randint(5, WIDTH-5)
    horse.y = randint(5, HEIGHT-5)
    tiger.x = randint(5, WIDTH-5)
    tiger.y = randint(5, HEIGHT-5)
    panda.x = randint(5, WIDTH-5)
    panda.y = randint(5, HEIGHT-5)
    lion.x = randint(5, WIDTH-5)
    lion.y = randint(5, HEIGHT-5)
    monkey.x = randint(5, WIDTH-5)
    monkey.y = randint(5, HEIGHT-5)
def on_mouse_down (pos):
    global score
    global message
    print(pos)
    if horse.collidepoint(pos) or tiger.collidepoint(pos) or panda.collidepoint(pos) or monkey.collidepoint(pos) or lion.collidepoint(pos):
        score = score+1
        randomXY()
    message = score
    print(score)
randomXY()
pgzrun.go()
