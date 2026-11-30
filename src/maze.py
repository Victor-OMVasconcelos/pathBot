from objects import Objects
import pygame
class Maze:
    def __init__(self):
        self.white = (255, 255, 255)
        self.green = (136,231,136)
        self.end_rect_1 = ""
        self.end_rect_2 = ""

    def draw_grid(self, block, marginx, marginy, width, height, screen,
              visited_1, visited_2):
        # Draws a 10x10 grid
        purple = (150, 70, 200)

        # First maze
        for ix in range(10):
            for iy in range(10):
                x = marginx + ix * block
                y = marginy + iy * block
                rec = pygame.Rect(x, y, block, block)

                if (ix + 1, iy + 1) == (10, 10):
                    pygame.draw.rect(screen, self.green, rec)
                    self.end_rect_1 = rec
                else:
                    if (ix + 1, iy + 1) in visited_1:
                        pygame.draw.rect(screen, purple, rec)

                    pygame.draw.rect(screen, self.white, rec, 1)

        # Second maze
        for ix in range(10):
            for iy in range(10):
                x = width * 0.55 + ix * block
                y = marginy + iy * block
                rec = pygame.Rect(x, y, block, block)

                if (ix + 1, iy + 1) == (10, 10):
                    pygame.draw.rect(screen, self.green, rec)
                    self.end_rect_2 = rec
                else:
                    if (ix + 1, iy + 1) in visited_2:
                        pygame.draw.rect(screen, purple, rec)

                    pygame.draw.rect(screen, self.white, rec, 1)