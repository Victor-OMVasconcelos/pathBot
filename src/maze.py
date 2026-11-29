from objects import Objects
import pygame
class Maze:
    def __init__(self):
        self.white = (255, 255, 255)
        self.green = (136,231,136)
        self.end_rect_1 = ""
        self.end_rect_2 = ""

    def draw_grid(self,block,marginx,marginy,width,height,screen):
        # Draws a 10x10 grid

        inbetween_space = width * 0.1
        for ix in range(10):
            for iy in range (10):
                x = marginx + ix * block
                y = marginy + iy * block
                if ix == 9 and iy == 9:
                    rec = pygame.Rect(x,y,block,block)
                    pygame.draw.rect(screen, self.green, rec)
                    self.end_rect_1 = rec
                else:
                    rec = pygame.Rect(x,y,block,block)
                    pygame.draw.rect(screen, self.white, rec, 1)

        for ix in range(10):
            for iy in range(10):
                x = width * 0.55 + ix * block
                y = marginy + iy * block
                if ix == 9 and iy == 9:
                    rec = pygame.Rect(x,y,block,block)
                    pygame.draw.rect(screen, self.green, rec)
                    self.end_rect_2 = rec
                else:
                    rec = pygame.Rect(x,y,block,block)
                    pygame.draw.rect(screen, self.white, rec, 1)