import pygame
class Maze:
    def __init__(self):
        self.white = (255, 255, 255)

    def draw_grid(self,width,height,screen):
        block_height = height // 10
        block_width = width // 10
        for x in range(50,width,block_width):
            for y in range(50,height,block_height):
                rec = pygame.Rect(x,y,block_width,block_height)
                pygame.draw.rect(screen, self.white, rec, 1)