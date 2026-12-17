from settings import *
from Game3 import *
from Thekest import *

class BUBUBUBullet(pygame.sprite.Sprite):
    def __init__(self, x, y, xspeed, yspeed):
        super().__init__()
        self.animation_framesES = [pygame.transform.scale(pygame.image.load("images/enemyBUTT.png").convert_alpha(), (TILESIZE, TILESIZE))]
        self.image = self.animation_framesES[0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.xspeed = xspeed
        self.yspeed = yspeed

    def update(self):
        self.rect.x += self.xspeed
        self.rect.y += self.yspeed