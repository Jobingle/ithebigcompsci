import pygame, sys, random ,math
pygame.init()
ionfo = pygame.display.Info()

background_colour = (143,143,143)
screen_width = ionfo.current_w
screen_height = ionfo.current_h
BLACK = (0,0,0)
WHITE = (255,255,255)
TEXTCOLOUR = (171,55,87)
#playa
speed = 2.5
#time
FPS = 60
fpsClock = pygame.time.Clock()
font = pygame.font.Font(None, 100)
#startscreen first draft
fontObjfirst = pygame.font.SysFont('impact', 100)
fontObjsecond = pygame.font.SysFont('impact', 50)
startscreentext1 = fontObjfirst.render('Are you ready . . .', True, TEXTCOLOUR, None)
startscreentext2 = fontObjsecond.render('press enter to start mission', True, TEXTCOLOUR, None)
#Startscreenfinal
bootup = pygame.image.load('images/startscreen.png')
bootupL = pygame.image.load('images/loseese.png')
bootupw = pygame.image.load('images/W.png')
bootupimage = pygame.transform.scale(bootup, (screen_width, screen_height))
looseimage = pygame.transform.scale(bootupL, (screen_width, screen_height))
winimage = pygame.transform.scale(bootupw, (screen_width, screen_height))#
floor = pygame.image.load('images/THE POWER OFF FRIENDSHIP!!!.png')
#THE MAP!!!
TILESIZE = 50
Gridwidth= screen_width / TILESIZE
gridheight= screen_height /TILESIZE
