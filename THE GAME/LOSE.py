import pygame
from settings import *
from game import *

class looser:
    def __init__(self):
        self.screen = pygame.display.set_mode((screen_width, screen_height), pygame.FULLSCREEN)
        pygame.display.set_caption('loser')
        # Variable to keep game loop running
        self.running = True

    def play(self):
        # game loop
        while self.running:
        # for loop through the event queue  
            for event in pygame.event.get():
                # Check for QUIT event      
                if event.type == pygame.QUIT:
                    self.running = False
            # display image as start screen
            self.screen.fill((background_colour))
            self.screen.blit(looseimage , (0,0))
            pygame.display.flip()
