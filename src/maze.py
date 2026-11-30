import pygame


class Maze:
    def __init__(self):
        self.end_rect_1 = None
        self.end_rect_2 = None

    def end_rects(self, block, marginx, marginy, width):
        # Retângulos da saída (10, 10) nos dois labirintos; o desenho fica no visual.py
        self.end_rect_1 = pygame.Rect(marginx + 9 * block, marginy + 9 * block, block, block)
        self.end_rect_2 = pygame.Rect(width * 0.55 + 9 * block, marginy + 9 * block, block, block)
