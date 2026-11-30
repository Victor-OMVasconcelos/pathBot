import pygame
import random

class Objects:
    def __init__(self):
        self.red = (255, 0, 0)

    def obstacle_generator(self):
        num_obstacles = random.randint(10,25)
        obstacle_pos = []
        invalid_pos = [(1,1),(10,10)]
        for _ in range(1,num_obstacles + 1):
            obstacle = (random.randint(1,10),random.randint(1,10))
            while obstacle in obstacle_pos or obstacle in invalid_pos:
                obstacle = (random.randint(1, 10), random.randint(1, 10))
            obstacle_pos.append(obstacle)
        return obstacle_pos

    def obstacle_rects(self, marginx, marginy, screen, block, obstacles):
        # Retângulos de colisão dos obstáculos nos dois labirintos (o desenho fica no visual.py)
        objects = []

        for x,y in obstacles:
            start_first_x = (block * (x - 1)) + marginx
            start_second_x = (block * (x - 1)) +  (screen.get_width() * 0.55)
            start_y = (block * (y - 1)) + marginy
            obj_rect_1 = pygame.Rect(start_first_x,start_y, block, block)
            obj_rect_2 = pygame.Rect(start_second_x,start_y, block, block)
            objects.extend([obj_rect_1, obj_rect_2])
        return objects