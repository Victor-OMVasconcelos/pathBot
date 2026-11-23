from objects import Objects
import pygame
class Maze:
    def __init__(self):
        self.white = (255, 255, 255)
        self.green = (136,231,136)
        self.end_rect = ""

    def draw_grid(self,block,margin,width,height,screen):
        # Draws a 10x10 grid
        block_width, block_height = block
        for ix, x in enumerate(range(margin,width - margin,block_width)):
            for iy, y in enumerate(range(margin,height - margin,block_height)):
                if ix == 9 and iy == 9:
                    rec = pygame.Rect(x,y,block_width,block_height)
                    pygame.draw.rect(screen, self.green, rec)
                    self.end_rect = rec
                else:
                    rec = pygame.Rect(x,y,block_width,block_height)
                    pygame.draw.rect(screen, self.white, rec, 1)