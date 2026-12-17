import pygame
from settings import *
from pathfinding.core.grid import Grid
from pathfinding.finder.a_star import AStarFinder
from game import *
from projectile import *

class enemyY(pygame.sprite.Sprite):
    def __init__(self, x, y,width ,height,matrix,face, player):
        super().__init__()
        self.rect = pygame.Rect(x,y,width,height)
        self.grid_width = 1950 // TILESIZE
        self.grid_height = 1050 // TILESIZE
        self.sneaky = True
        self.matrix = matrix
        self.player = player
        self.anmove = False
        new_size = (width,height)
        self.speed = 0.5
        self.xspeed = 0 
        self.yspeed = 0
        self.mask = None
        self.direction = face
        self.aggro = False
        self.animation_count = 0
        self.animation_speed = 0.2 
        self.color = WHITE
        self.animation_framesER= [pygame.transform.scale(pygame.image.load("images/enemyW1L.png").convert_alpha(), new_size),pygame.transform.scale(pygame.image.load("images/enemyW2L.png").convert_alpha(), new_size)]
        self.animation_framesEL = [pygame.transform.scale(pygame.image.load("images/enemyW1R.png").convert_alpha(), new_size),pygame.transform.scale(pygame.image.load("images/enemyW2R.png").convert_alpha(), new_size)]
        self.animation_framesES = [pygame.transform.scale(pygame.image.load("images/enemystand.png").convert_alpha(), new_size)]
        self.animation_framesESR = [pygame.transform.scale(pygame.image.load("images/enemyfaceR.png").convert_alpha(), new_size)]
        self.animation_framesESL = [pygame.transform.scale(pygame.image.load("images/enemyfaceL.png").convert_alpha(), new_size)]
        self.animation_framesEB = [pygame.transform.scale(pygame.image.load("images/enemyBUTT.png").convert_alpha(), new_size)]
        self.image = self.animation_framesES[0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.shoots = False
        
    def animate(self):
        self.animation_count += self.animation_speed
        
        if self.direction == "L":
            if self.anmove == False:
                self.image = self.animation_framesESR[0]
            else:
                if self.animation_count >= len(self.animation_framesEL):
                    self.animation_count = 0
                self.image = self.animation_framesEL[int(self.animation_count)]
                
        elif self.direction == "R":
            if self.anmove == False:
                self.image = self.animation_framesESL[0]
            else: 
                if self.animation_count >= len(self.animation_framesER):
                    self.animation_count = 0
                self.image = self.animation_framesER[int(self.animation_count)]
            
        elif self.direction == "D":
            if self.animation_count >= len(self.animation_framesES):
                self.animation_count = 0
            self.image = self.animation_framesES[int(self.animation_count)]

        elif self.direction == "U":
            if self.animation_count >= len(self.animation_framesEB):
                self.animation_count = 0
            self.image = self.animation_framesEB[int(self.animation_count)]

    def update(self):
        self.animate()

    def move(self, dx , dy):
        self.rect.x += dx
        self.rect.y += dy

    def moveXL(self):
        self.xspeed = -0.5
        if self.direction != "L":
            self.direction = "L"
            self.animation_count = 0
        self.anmove = True

    def moveXR(self):
        self.xspeed = 0.5
        if self.direction != "R":
            self.direction = "R"
            self.animation_count = 0
        self.anmove = True
        
    def moveU(self):
        self.yspeed = -0.5
        if self.direction != "U":
            self.direction = "U"
            self.animation_count = 0
        self.anmove = True

    def moveD(self):
        self.yspeed = 0.5
        if self.direction != "D":
            self.direction = "D"
            self.animation_count = 0
        self.anmove = True

    def stop(self):
        self.xspeed = 0
        self.yspeed = 0
        self.anmove = False
    
    def aggrocheck(self):
        self.aggro = True

    def movetoplayer(self):
        mapX = self.grid_width
        mapY = self.grid_height
        grid = Grid(matrix=self.matrix)
        start_x = self.rect.x // TILESIZE
        start_y = self.rect.y // TILESIZE
        end_x = (self.player.rect.x // TILESIZE)-TILESIZE
        end_y = (self.player.rect.y // TILESIZE)
        start_x =max(0, min(start_x, mapX - 1))
        start_y = max(0, min(start_y, mapY - 1))
        end_x = max(0, min(end_x, mapX - 1))
        end_y = max(0, min(end_y, mapY - 1))
        start = grid.node(start_x, start_y)
        end = grid.node(end_x, end_y)
        finder = AStarFinder()
        path, runs = finder.find_path(start, end, grid)
        if len(path) > 1:
            next_node = path[1]
            self.xspeed = 0
            self.yspeed = 0
            #gracias hasattr absolute legend
            if hasattr(next_node, 'x'):
                nx, ny = next_node.x, next_node.y
            else:
                nx, ny = next_node[0], next_node[1]
            if (nx, ny) == (start_x + 1, start_y):
                self.moveXR()
            elif (nx, ny) == (start_x - 1, start_y):
                self.moveXL()
            elif (nx, ny) == (start_x, start_y + 1):
                self.moveD()
            elif (nx, ny) == (start_x, start_y - 1):
                self.moveU()
        elif len(path) == 1:
            self.stop()
    

    def shootcheck(self):
        if self.aggro == True:
            if self.direction == "L" and self.player.rect.x == -self.rect.x:
                self.shoots=True
                print("LEFT SHOOT")
            elif self.direction == "R" and self.player.rect.x == self.rect.x:
                self.shoots=True
                print("RIGHT SHOOT")
            elif self.direction == "U" and self.player.rect.y == self.rect.y:
                self.shoots=True
                print("UP SHOOT")
            elif self.direction == "D" and self.player.rect.y == -self.rect.y:
                self.shoots=True
                print("DOWN SHOOT")
            else:
                self.shoots=False
    def shoot(self):
        if self.aggro == True and self.shoots == True:

            if self.direction == "L":
                shot = BUBUBUBullet(self.rect.x, self.rect.y, -5, 0)
            elif self.direction == "R":
                shot = BUBUBUBullet(self.rect.x, self.rect.y, 5, 0)
            elif self.direction == "U":
                shot = BUBUBUBullet(self.rect.x, self.rect.y, 0, -5)
            elif self.direction == "D":
                shot = BUBUBUBullet(self.rect.x, self.rect.y, 0, 5)
            return shot
        else:
            return None

    def loop(self, fps):
        self.Lmove = (self.rect.x,self.rect.y)
        self.move(self.xspeed,self.yspeed)