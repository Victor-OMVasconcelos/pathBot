from objects import Objects
import pygame
class Maze:
    def __init__(self):
        self.white = (255, 255, 255)

    def draw_grid(self,block,margin,width,height,screen):
        # Draws a 10x10 grid
        block_width, block_height = block
        for x in range(margin,width - margin,block_width):
            for y in range(margin,height - margin,block_height):
                rec = pygame.Rect(x,y,block_width,block_height)
                pygame.draw.rect(screen, self.white, rec, 1)