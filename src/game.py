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
        self.block = self.maze.get_block_size(self.window_width, self.window_height,self.margin)
        self.robot = Robot(self.screen, self.block, self.margin)

    def start(self):
        while self.running:
            self.screen.fill(self.black)
            self.handle_events()
            self.maze.draw_grid(self.window_width, self.window_height, self.screen, self.block, self.margin)
            self.robot.draw()
            pygame.display.flip()
            self.clock.tick(60)

    def stop(self):
        self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stop()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.robot.move(up=True)
                if event.key == pygame.K_DOWN:
                    self.robot.move(down=True)
                if event.key == pygame.K_LEFT:
                    self.robot.move(left=True)
                if event.key == pygame.K_RIGHT:
                    self.robot.move(right=True)