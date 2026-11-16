import pygame

class Robot:
    def __init__(self, screen, block, margin):
        self.screen = screen
        self.position = (0, 0)
        self.margin = margin
        self.speed = 40

        # Gets the sprite in the sprite sheet
        self.robot_sheet = pygame.image.load("assets/goblin_walk.png").convert_alpha()
        self.robot = self.robot_sheet.subsurface(pygame.Rect(0, 0, 32, 24))

        # Gets only the area of the sprite with visible pixels and scales it
        visible_area = self.robot.get_bounding_rect()
        self.robot = self.robot.subsurface(visible_area)
        self.robot = pygame.transform.scale(
            self.robot, 
            (self.robot.get_width() * 2, self.robot.get_height() * 2)
        )

        self.robot_rect = self.robot.get_rect()

        # Gets the initial center positions
        self.block_width, self.block_height = block
        self.initial_center_x = self.margin + (self.block_width // 2)
        self.initial_center_y = self.margin + (self.block_height // 2)

        # 10 is an arbitrary number to make the robots height more centered
        self.initial_pos = (self.initial_center_x, self.initial_center_y)
        
        self.robot_rect.center = self.initial_pos
        screen.blit(self.robot, self.robot_rect)

    def draw(self):
        self.screen.blit(self.robot, self.robot_rect)

    def move(self, up=False, down=False, left=False, right=False):
        # Alters current position based on input
        if up and self.robot_rect.center[1] > self.initial_center_y:
            self.robot_rect.y -= self.speed
        if down and self.robot_rect.center[1] < (self.screen.get_height() - self.initial_center_y):
            self.robot_rect.y += self.speed
        if left and self.robot_rect.center[0] > self.initial_center_x:
            self.robot_rect.x -= self.speed
        if right and self.robot_rect.center[0] < self.screen.get_width() - self.initial_center_x:
            self.robot_rect.x += self.speed
