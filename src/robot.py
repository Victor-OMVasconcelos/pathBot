import pygame

class Robot:
    def __init__(self):
        self.position = (0, 0)
        self.speed = 0
        self.energy_gained = 0
        self.visited_energy = []
        self.step_count = 0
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
        self.robot_rect = self.robot.get_rect(

        )
        self.initial_pos = (0,0)
        self.robot_rect.center = self.initial_pos 

    def draw(self, screen):
        screen.blit(self.robot, self.robot_rect)

    def move(self, screen, obstacle, energy, up=False, down=False, left=False, right=False):
        # Alters current position based on input
        original_x = self.robot_rect.x
        original_y = self.robot_rect.y
        if up and self.robot_rect.center[1] > self.initial_pos[1]:
            self.robot_rect.y -= self.speed
            self.energy_gained -= 1
            if self.check_colissions(obstacle, energy):
                self.robot_rect.y += self.speed
                self.energy_gained += 1

        if down and self.robot_rect.center[1] < (screen.get_height() - self.initial_pos[1]):
            self.robot_rect.y += self.speed
            self.energy_gained -= 1
            if self.check_colissions(obstacle, energy):
                self.robot_rect.y -= self.speed
                self.energy_gained += 1

        if left and self.robot_rect.center[0] > self.initial_pos[0]:
            self.robot_rect.x -= self.speed
            self.energy_gained -= 1
            if self.check_colissions(obstacle, energy):
                self.robot_rect.x += self.speed
                self.energy_gained += 1

        if right and self.robot_rect.center[0] < (screen.get_width() - self.initial_pos[0]):
            self.robot_rect.x += self.speed
            self.energy_gained -= 1
            if self.check_colissions(obstacle, energy):
                self.robot_rect.x -= self.speed
                self.energy_gained += 1

        if self.robot_rect.x != original_x or self.robot_rect.y != original_y:
            self.step_count += 1


    def get_initial_positions(self,block,margin):
        # Gets the initial center positions
        block_width, block_height = block
        self.speed = block_width
        initial_center_x = margin + (block_width // 2)
        initial_center_y = margin + (block_height // 2)

        # 10 is an arbitrary number to make the robots height more centered
        return (initial_center_x, initial_center_y)
    
    def check_colissions(self, obstacle, energy):
        for obst in obstacle:
            if self.robot_rect.colliderect(obst):
                return True
        
        for eng in energy:
            if self.robot_rect.colliderect(eng[0]):
                self.energy_gained += eng[1] + 1 # +1 to return the cost of moving
                self.visited_energy.append(eng[0])

        return False
        