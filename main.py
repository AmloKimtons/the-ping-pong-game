from pygame import *
from SpriteClasses import GameSprite, Player


background = (200,255,255)  # Red/Green/Blue


width = 700
height = 500


window = display.set_mode( (width, height) )
window.fill(background)

clock = time.Clock()

ball = GameSprite('ball.png', width/2, height/2, 50, 50, 3)
racket_left = Player('racket.png', 2, height/2, 65, 65, 3)
racket_right = Player('racket.png', width - 65, height/2, 65, 65, 3) 

game = True



while game: 
    window.fill(background)

    ball.reset(window)

    racket_left.reset(window)

    racket_right.reset(window)

    for e in event.get():
        if e.type == QUIT:
            game = False


    display.update()
    clock.tick(60)