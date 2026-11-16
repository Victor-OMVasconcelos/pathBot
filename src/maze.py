import pygame
class Maze:
    def __init__(self):
        self.white = (255, 255, 255)

    def draw_grid(self,width,height,screen,block,margin):
        # Draws a 10x10 grid
        block_width, block_height = block
        for x in range(margin,width - margin,block_width):
            for y in range(margin,height - margin,block_height):
                rec = pygame.Rect(x,y,block_width,block_height)
                pygame.draw.rect(screen, self.white, rec, 1)

    def get_block_size(self,width,height,margin):
        # Gets the maze block size, 1/10 of the window (excluding margins)
        block_height = (height - (margin * 2)) // 10
        block_width = (width - (margin * 2)) // 10
        return block_width,block_height