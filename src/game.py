import pygame

from maze import Maze
from robot import Robot 

class Game:
    def __init__(self):
        self.black = (0, 0, 0)
        self.window_height = 500
        self.window_width = 500
        self.margin = 50
        self.block = self.get_block_size()
        pygame.init()

        self.screen = pygame.display.set_mode((self.window_width, self.window_height))
        self.clock = pygame.time.Clock()
        self.running = True
        pygame.display.set_caption("Game Window")

        self.maze = Maze(self.window_width, self.window_height, self.screen, self.block, self.margin)
        self.robot = Robot(self.screen, self.block, self.margin)

    def start(self):
        while self.running:
            # Each frame redraws the background, gets robot position, redraws grid and then redraws robot
            self.screen.fill(self.black)
            self.maze.draw_grid()
            self.handle_events()
            self.robot.draw()
            pygame.display.flip()
            self.clock.tick(60)

    def stop(self):
        self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stop()
            # Gets user input for movement. Each press only registers a single input.
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    self.robot.move(up=True)
                if event.key == pygame.K_DOWN:
                    self.robot.move(down=True)
                if event.key == pygame.K_LEFT:
                    self.robot.move(left=True)
                if event.key == pygame.K_RIGHT:
                    self.robot.move(right=True)

    def get_block_size(self):
        # Gets the maze block size, 1/10 of the window (excluding margins)
        block_height = (self.window_height - (self.margin * 2)) // 10
        block_width = (self.window_width - (self.margin * 2)) // 10
        return block_width,block_height