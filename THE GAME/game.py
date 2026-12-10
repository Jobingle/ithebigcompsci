import pygame
from settings import *
from LOSE import looser
from ENemy import *
from win import *
from walls import *
import math
from pathfinding.core.grid import Grid
from pathfinding.finder.a_star import AStarFinder
from Game2 import Gameygamerson2

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y,width ,height):
        super().__init__()
        self.rect = pygame.Rect(x,y,width,height)
        new_size = (width,height)
        self.speed = 2.5
        self.xspeed = 0 
        self.yspeed = 0
        self.mask = None
        self.direction = "L"
        self.animation_count = 0
        self.animation_speed = 0.1 
        self.color = WHITE
        self.animation_framesPL = [pygame.transform.scale(pygame.image.load("images/playerWL1.png").convert_alpha(), new_size),pygame.transform.scale(pygame.image.load("images/playerWL2.png").convert_alpha(), new_size)]
        self.animation_framesPR = [pygame.transform.scale(pygame.image.load("images/playerWR1.png").convert_alpha(), new_size),pygame.transform.scale(pygame.image.load("images/playerWR2.png").convert_alpha(), new_size)]
        self.animation_framesPS = [pygame.transform.scale(pygame.image.load("images/playerstand.png").convert_alpha(), new_size)]
        self.animation_framesPiney = [pygame.transform.scale(pygame.image.load("images/piney.png").convert_alpha(), new_size),pygame.transform.scale(pygame.image.load("images/piney.png").convert_alpha(), new_size)]
        self.image = self.animation_framesPS[0]
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
#animation
    def animate(self):
        self.animation_count += self.animation_speed       
        if self.direction == "L":
            if self.animation_count >= len(self.animation_framesPL):
                self.animation_count = 0
            self.image = self.animation_framesPL[int(self.animation_count)]   
        elif self.direction == "q":
            if self.animation_count >= len(self.animation_framesPL):
                self.animation_count = 0
            self.image = self.animation_framesPiney[int(self.animation_count)]
        elif self.direction == "R":
            if self.animation_count >= len(self.animation_framesPR):
                self.animation_count = 0
            self.image = self.animation_framesPR[int(self.animation_count)]   

        elif self.direction in ("U", "D"):
            if self.animation_count >= len(self.animation_framesPS):
                self.animation_count = 0
            self.image = self.animation_framesPS[int(self.animation_count)]

    def update(self):
        self.animate()
#move!!!!!!!
    def move(self, dx , dy):
        self.rect.x += dx
        self.rect.y += dy

    def moveXL(self, speed):
        self.xspeed = -speed
        if self.direction != "L":
            self.direction = "L"
            self.animation_count = 0
    def moveXR(self, speed):
        self.xspeed = speed
        if self.direction != "R":
            self.direction = "R"
            self.animation_count = 0
    def moveU(self, speed):
        self.yspeed = -speed
        if self.direction != "U":
            self.direction = "U"
            self.animation_count = 0
    def moveD(self, speed):
        self.yspeed = speed
        if self.direction != "D":
            self.direction = "D"
            self.animation_count = 0

    def loop(self, fps):
        self.Lmove = (self.rect.x,self.rect.y)
        self.move(self.xspeed,self.yspeed)     
#argyblargybarggg important map stuff kid of not really
mapx = 1950
mapy = 1050
#ergyblergyblerggg new class setup and creation of map/setup
class Gameygamerson:
    def __init__(self):
        self.screen = pygame.display.set_mode((1950,1050))
        pygame.display.set_caption('Seth the Spy')
        self.runninging = True
        self.door = theD_O_R_E(20, 997.5 , TILESIZE,TILESIZE)
        self.all_sprites = pygame.sprite.Group()
        self.wall_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.door)
        self.grid_width = 1950 // TILESIZE
        self.grid_height = 1050 // TILESIZE
        self.sneaky = True
        self.matrix = [
            [0,0,0,0,0,0,0,0,0,1,1,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
            [0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
            [0,0,2,2,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,1,1,1,0,0,1,1,0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,0,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,1,1,1,0,0,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,1,1,1,0,2,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,0,0,1,1,0,0,2,0,0,2,0,0,0,0,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [0,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,0,0,0],
            [0,1,1,1,1,1,1,1,0,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,0,2,0],
            [0,0,0,0,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,0,0,0],
            [0,0,2,2,0,0,0,0,0,0,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,0],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0,0,0,0,0,0,1,1,1,1,1,0],
            [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,0],
            [1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]]
        #enemy and player setup
        #seth the spy
        self.player = Player(500,20,TILESIZE,TILESIZE)
        #Danly Daniel
        self.enemyX = enemyX(52, 600 , TILESIZE,TILESIZE, self.matrix, "U", self.player)
        #beastie
        self.enemyX2 = enemyX(700, 200 , TILESIZE,TILESIZE, self.matrix, "D", self.player)
        #stan
        self.enemyX3 = enemyX(1250, 750 ,TILESIZE,TILESIZE, self.matrix, "L", self.player)
        #James
        self.enemyX4 = enemyX(500, 550 ,TILESIZE,TILESIZE, self.matrix, "R", self.player)
        self.all_sprites.add(self.player)
        self.all_sprites.add(self.enemyX)
        self.all_sprites.add(self.enemyX2)
        self.all_sprites.add(self.enemyX3)
        self.all_sprites.add(self.enemyX4)
        #39
        #20
        #map generation of objcts/ posters
    def mapGen(self): 
        for row in range(len(self.matrix)):
            for i in range(len(self.matrix[row])):
                if self.matrix[row][i] == 0:
                    new_wall = THEWALL(i * TILESIZE, row * TILESIZE , TILESIZE , TILESIZE)
                    print(i * TILESIZE, row * TILESIZE)
                    self.all_sprites.add(new_wall)
                    self.wall_sprites.add(new_wall)
                if self.matrix[row][i] == 2:
                    new_wall = THEposter(i * TILESIZE, row * TILESIZE , TILESIZE , TILESIZE)
                    print(i * TILESIZE, row * TILESIZE)
                    self.all_sprites.add(new_wall)
                    self.wall_sprites.add(new_wall)
#Player moves!!!!
    def pmove(self, player):
        keys = pygame.key.get_pressed() 
        player.xspeed = 0
        player.yspeed = 0
        if keys[pygame.K_LEFT]:
          player.moveXL(player.speed)
        elif keys[pygame.K_RIGHT]:
          player.moveXR(player.speed)
        elif keys[pygame.K_UP]:
          player.moveU(player.speed)
        elif keys[pygame.K_DOWN]:
          player.moveD(player.speed)
        screen_rect = self.screen.get_rect()
        player.rect.clamp_ip(screen_rect)
#Enemy moves !!!!
    def Emovebutfrthistime(self, enemyX):
        if self.player.rect.x// TILESIZE == enemyX.rect.x//TILESIZE:
            startetY = enemyX.rect.y // TILESIZE
            endetY = self.player.rect.y // TILESIZE
            wall_that_is_in_between_them_dundundunnnnnnnn = False
            for y in range(min(startetY, endetY), max(startetY, endetY) + 1):
                if self.matrix[y][enemyX.rect.x // TILESIZE] == 0:
                    wall_that_is_in_between_them_dundundunnnnnnnn = True
            if not wall_that_is_in_between_them_dundundunnnnnnnn:
                self.sneaky = False
        if self.sneaky == False:  
            enemyX.movetoplayer(self.player, enemyX)   
#another one
    def Emovebutfrthistime_down(self, enemyX):
        if self.player.rect.x // TILESIZE == enemyX.rect.x // TILESIZE:
            startetY = enemyX.rect.y // TILESIZE
            endetY = self.player.rect.y // TILESIZE
            if endetY > startetY:
                wall_that_is_in_between_them_dundundunnnnnnnn = False
                for y in range(startetY, endetY + 1):
                    if self.matrix[y][enemyX.rect.x // TILESIZE] == 0:
                        wall_that_is_in_between_them_dundundunnnnnnnn = True
                if not wall_that_is_in_between_them_dundundunnnnnnnn:
                    self.sneaky = False
        if self.sneaky == False:
            enemyX.movetoplayer(self.player, enemyX)
#    def Emove2( self, enemyX2):
#        v_w = 20
#        v_h = 1950
#        vision_x = enemyX2.rect.centerx - (v_w // 2)
#        vision_y = enemyX2.rect.bottom 
#        vision_rect = pygame.Rect(vision_x, vision_y, v_w, v_h)
#        if vision_rect.colliderect(self.player.rect):
#            self.sneaky = False
#        if self.sneaky == False:
#            self.enemyX2.movetoplayer(self.player, enemyX2)
#another one
    def Emovebutfrthistime_left(self, enemyX):
        if self.player.rect.y // TILESIZE == enemyX.rect.y // TILESIZE:
            startetX = enemyX.rect.x // TILESIZE
            endetX = self.player.rect.x // TILESIZE
            if endetX < startetX:  #playerLEFT
                wall_that_is_in_between_them_dundundunnnnnnnn = False
                for x in range(endetX, startetX + 1):
                    if self.matrix[enemyX.rect.y // TILESIZE][x] == 0:
                        wall_that_is_in_between_them_dundundunnnnnnnn = True
                if not wall_that_is_in_between_them_dundundunnnnnnnn:
                    self.sneaky = False
        if self.sneaky == False:
            enemyX.movetoplayer(self.player, enemyX)
#another one
    def Emovebutfrthistime_right(self, enemyX):
        if self.player.rect.y // TILESIZE == enemyX.rect.y // TILESIZE:
            startetX = enemyX.rect.x // TILESIZE
            endetX = self.player.rect.x // TILESIZE
            if endetX > startetX:  #player is specifically RIGHT
                wall_that_is_in_between_them_dundundunnnnnnnn = False
                for x in range(startetX, endetX + 1):
                    if self.matrix[enemyX.rect.y // TILESIZE][x] == 0:
                        wall_that_is_in_between_them_dundundunnnnnnnn = True
                if not wall_that_is_in_between_them_dundundunnnnnnnn:
                    self.sneaky = False
        if self.sneaky == False:
            enemyX.movetoplayer(self.player, enemyX)
#boo!
    def sneakyreset(self,new_size,):
        self.sneaky = True
        self.player.direction = "q"

#drawninininginigng on the screen

    def run(self):
        self.mapGen()
        while self.runninging: 
            fpsClock.tick(FPS)
            for event in pygame.event.get():    
                if event.type == pygame.QUIT:
                    self.runninging = False
            
            floorsome = pygame.transform.scale(floor, (screen_width, screen_height))
            self.screen.blit(floorsome, (0,0))

            self.pmove(self.player)
            self.player.loop(FPS)
            keys = pygame.key.get_pressed()
            if keys[pygame.K_c]:
                self.sneakyreset((TILESIZE, TILESIZE))
#move enemy pleases and thank yous
            self.Emovebutfrthistime(self.enemyX)
            self.enemyX.loop(FPS)
            self.Emovebutfrthistime_down(self.enemyX2)
            self.enemyX2.loop(FPS)
            self.Emovebutfrthistime_left(self.enemyX3)
            self.enemyX3.loop(FPS)
            self.Emovebutfrthistime_right(self.enemyX4)
            self.enemyX4.loop(FPS)
#wall collision player
            for wall in self.wall_sprites:
                if self.player.rect.colliderect(wall):
                    if self.player.direction == "L":
                        self.player.rect.left = wall.rect.right
                    elif self.player.direction == "R":
                        self.player.rect.right = wall.rect.left
                    elif self.player.direction == "U":
                        self.player.rect.top = wall.rect.bottom
                    elif self.player.direction == "D":
                        self.player.rect.bottom = wall.rect.top
#enemy collision player        

            if self.player.rect.colliderect(self.enemyX.rect):
                newgame = looser()
                newgame.play()
                self.runninging = False

            if self.player.rect.colliderect(self.enemyX2.rect):
                newgame = looser()
                newgame.play()
                self.runninging = False

            if self.player.rect.colliderect(self.enemyX3.rect):
                newgame = looser()
                newgame.play()
                self.runninging = False

            if self.player.rect.colliderect(self.enemyX4.rect):
                newgame = looser()
                newgame.play()
                self.runninging = False
#door collision player
            if self.player.rect.colliderect(self.door.rect):
                newgame = Gameygamerson2()
                newgame.run()
                self.runninging = False
#update the display

            self.all_sprites.update()
            self.all_sprites.draw(self.screen)
            pygame.display.update()