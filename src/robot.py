import pygame

class Robot:
    def __init__(self, screen, block, margin):
        self.screen = screen
        self.position = (0, 0)
        self.speed = 40
        self.robot_sheet = pygame.image.load("assets/goblin_walk.png").convert_alpha()
        self.robot = self.robot_sheet.subsurface(pygame.Rect(0, 0, 32, 24))
        self.robot = pygame.transform.scale(self.robot, (32 * 2, 24 * 2))
        self.robot_rect = self.robot.get_rect()

        block_width, block_height = block

        # 10 is an arbitrary number to make the robots height more centered
        self.initial_pos = (margin + (block_width // 2), margin + (block_height // 2) - 10) 
        
        self.robot_rect.center = self.initial_pos
        screen.blit(self.robot, self.robot_rect)

    def draw(self):
        self.screen.blit(self.robot, self.robot_rect)
        
    def move(self, up=False, down=False, left=False, right=False):
        if up:
            self.robot_rect.y -= self.speed
        if down:
            self.robot_rect.y += self.speed
        if left:
            self.robot_rect.x -= self.speed
        if right:
            self.robot_rect.x += self.speed
