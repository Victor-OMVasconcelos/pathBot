import pygame

from maze import Maze
from robot import Robot 
from objects import Objects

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

        self.maze = Maze()
        self.robot = Robot()
        self.objects = Objects()

        self.screen.fill(self.black)
        self.maze.draw_grid(
            self.block,
            self.margin,
            self.window_width,
            self.window_height,
            self.screen
        )
        self.robot.initial_pos = self.robot.get_initial_positions(self.block,self.margin)
        self.robot.robot_rect.center = self.robot.initial_pos
        self.robot.draw(self.screen)

        self.obstacles = self.objects.obstacle_generator()
        self.obstacle_rect = self.objects.draw_obstacles(
            self.margin,
            self.screen,
            self.block,
            self.obstacles
        )

    def start(self):
        while self.running:
            # Each frame redraws the background, gets robot position, redraws grid and then redraws robot
            self.screen.fill(self.black)
            self.maze.draw_grid(
                self.block,
                self.margin,
                self.window_width,
                self.window_height,
                self.screen
            )
            self.obstacle_rect = self.objects.draw_obstacles(
                self.margin,
                self.screen,
                self.block,
                self.obstacles
            )
            self.handle_events()
            self.robot.draw(self.screen)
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
                    self.robot.move(
                        self.screen,
                        self.obstacle_rect,
                        up=True
                    )
                if event.key == pygame.K_DOWN:
                    self.robot.move(
                        self.screen,
                        self.obstacle_rect,
                        down=True
                    )
                if event.key == pygame.K_LEFT:
                    self.robot.move(
                        self.screen,
                        self.obstacle_rect,
                        left=True
                    )
                if event.key == pygame.K_RIGHT:
                    self.robot.move(
                        self.screen,
                        self.obstacle_rect,
                        right=True
                    )

    def get_block_size(self):
        # Gets the maze block size, 1/10 of the window (excluding margins)
        block_height = (self.window_height - (self.margin * 2)) // 10
        block_width = (self.window_width - (self.margin * 2)) // 10
        return block_width,block_height