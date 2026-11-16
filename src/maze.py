from objects import Objects
import pygame
class Maze:
    def __init__(self,width,height,screen,block,margin):
        self.white = (255, 255, 255)
        self.width = width
        self.height = height
        self.screen = screen
        self.block = block
        self.margin = margin
        self.object = Objects()
        self.object_pos = self.object.obstacle_generator()
        self.object.draw_obstacles(margin, screen, block, self.object_pos)

    def draw_grid(self):
        # Draws a 10x10 grid
        block_width, block_height = self.block
        for x in range(self.margin,self.width - self.margin,block_width):
            for y in range(self.margin,self.height - self.margin,block_height):
                rec = pygame.Rect(x,y,block_width,block_height)
                pygame.draw.rect(self.screen, self.white, rec, 1)
        self.object.draw_obstacles(self.margin, self.screen, self.block, self.object_pos)