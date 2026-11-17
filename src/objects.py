import pygame
import random

class Objects:
    def __init__(self):
        self.red = (255, 0, 0)

    def obstacle_generator(self):
        num_obstacles = random.randint(15,20)
        obstacle_pos = []
        invalid_pos = [(1,1),(10,10)]
        for _ in range(1,num_obstacles + 1):
            obstacle = (random.randint(1,10),random.randint(1,10))
            while obstacle in obstacle_pos or obstacle in invalid_pos:
                obstacle = (random.randint(1, 10), random.randint(1, 10))
            obstacle_pos.append(obstacle)
        return obstacle_pos

    def draw_obstacles(self, margin, screen, block, obstacles):
        # Example: (2,2)
        block_width, block_height = block
        objects = []

        for x,y in obstacles:
            start_x = (block_width * (x - 1)) + margin
            start_y = (block_height * (y - 1)) + margin
            obj_rect = pygame.draw.rect(screen, self.red, pygame.Rect(start_x,start_y, block_width, block_height))
            objects.append(obj_rect)
        return objects