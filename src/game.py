import pygame

from maze import Maze
from robot import Robot 

class Game:
    def __init__(self):

        self.black = (0, 0, 0)
        self.window_height = 500
        self.window_width = 500
        self.margin = 50

        pygame.init()

        self.screen = pygame.display.set_mode((self.window_width, self.window_height))
        self.clock = pygame.time.Clock()
        self.running = True
        pygame.display.set_caption("Game Window")

        self.maze = Maze()
        self.robot = Robot()

    def start(self):
        while self.running:
            self.handle_events()
            self.screen.fill(self.black)
            block = self.maze.get_block_size(self.window_width, self.window_height,self.margin)
            self.maze.draw_grid(self.window_width, self.window_height, self.screen, block, self.margin)
            self.robot.draw(self.screen, block, self.margin)
            pygame.display.flip()
            self.clock.tick(60)

    def stop(self):
        self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stop()