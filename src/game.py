import pygame

from maze import Maze
class Game:
    def __init__(self):
        self.maze = Maze()

        self.black = (0, 0, 0)
        self.window_height = 500
        self.window_width = 500

        pygame.init()

        self.screen = pygame.display.set_mode((self.window_width, self.window_height))
        self.clock = pygame.time.Clock()
        self.running = True
        pygame.display.set_caption("Game Window")

    def start(self):
        while self.running:
            self.handle_events()
            self.screen.fill(self.black)
            self.maze.draw_grid(self.window_width - 50, self.window_height - 50, self.screen)
            pygame.display.flip()
            self.clock.tick(60)

    def stop(self):
        self.running = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stop()