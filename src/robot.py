import pygame

class Robot:
    def __init__(self):
        self.speed = 0
        self.energy_gained_1 = 0
        self.energy_gained_2 = 0
        self.visited_energy_1 = []
        self.visited_energy_2= []
        self.step_count_1 = 0
        self.step_count_2 = 0
        # Gets the sprite in the sprite sheet
        self.robot_sheet = pygame.image.load("assets/goblin_walk.png").convert_alpha()
        self.robot = self.robot_sheet.subsurface(pygame.Rect(0, 0, 32, 24))

        # Gets only the area of the sprite with visible pixels and scales it
        visible_area = self.robot.get_bounding_rect()
        self.robot = self.robot.subsurface(visible_area)
        self.robot = pygame.transform.scale(
            self.robot, 
            (self.robot.get_width() * 4, self.robot.get_height() * 4)
        )
        self.robot_rect_1 = self.robot.get_rect()
        self.robot_rect_2 = self.robot.get_rect()
        self.initial_pos_1 = (0,0)
        self.initial_pos_2 = (0,0)
        self.robot_rect_1.center = self.initial_pos_1
        self.robot_rect_2.center = self.initial_pos_2

    def ajustar_tamanho(self, block):
        # O sprite precisa caber numa célula, senão ele colide com obstáculos vizinhos
        altura = int(block * 0.78)
        largura = int(altura * self.robot.get_width() / self.robot.get_height())
        self.robot = pygame.transform.scale(self.robot, (largura, altura))
        self.robot_rect_1 = self.robot.get_rect(center=self.robot_rect_1.center)
        self.robot_rect_2 = self.robot.get_rect(center=self.robot_rect_2.center)

    def draw(self, screen):
        screen.blit(self.robot, self.robot_rect_1)
        screen.blit(self.robot, self.robot_rect_2)

    def move(self, screen, obstacle, energy, robot_id, up=False, down=False, left=False, right=False):
    
        if robot_id == 1:
            robot_rect = self.robot_rect_1
            initial_pos = self.initial_pos_1
            visited_energy = self.visited_energy_1
        else:
            robot_rect = self.robot_rect_2
            initial_pos = self.initial_pos_2
            visited_energy = self.visited_energy_2

        # Alters current position based on input
        original_x = robot_rect.x
        original_y = robot_rect.y

        if up and robot_rect.center[1] > initial_pos[1]:
            robot_rect.y -= self.speed
            if robot_id == 1:
                self.energy_gained_1 -= 1
            else:
                self.energy_gained_2 -= 1
            if self.check_colissions(obstacle, energy, robot_rect, robot_id, visited_energy):
                robot_rect.y += self.speed
                if robot_id == 1:
                    self.energy_gained_1 += 1
                else:
                    self.energy_gained_2 += 1

        if down and robot_rect.center[1] < initial_pos[1] + (9 * self.speed):
            robot_rect.y += self.speed
            if robot_id == 1:
                self.energy_gained_1 -= 1
            else:
                self.energy_gained_2 -= 1
            if self.check_colissions(obstacle, energy,robot_rect, robot_id, visited_energy):
                robot_rect.y -= self.speed
                if robot_id == 1:
                    self.energy_gained_1 += 1
                else:
                    self.energy_gained_2 += 1

        if left and robot_rect.center[0] > initial_pos[0]:
            robot_rect.x -= self.speed
            if robot_id == 1:
                self.energy_gained_1 -= 1
            else:
                self.energy_gained_2 -= 1
            if self.check_colissions(obstacle, energy, robot_rect, robot_id, visited_energy):
                robot_rect.x += self.speed
                if robot_id == 1:
                    self.energy_gained_1 += 1
                else:
                    self.energy_gained_2 += 1

        if right and robot_rect.center[0] < initial_pos[0] + (9 * self.speed):
            robot_rect.x += self.speed
            if robot_id == 1:
                self.energy_gained_1 -= 1
            else:
                self.energy_gained_2 -= 1
            if self.check_colissions(obstacle, energy, robot_rect, robot_id, visited_energy):
                robot_rect.x -= self.speed
                if robot_id == 1:
                    self.energy_gained_1 += 1
                else:
                    self.energy_gained_2 += 1

        if robot_rect.x != original_x or robot_rect.y != original_y:
            if robot_id == 1:
                self.step_count_1 += 1
            else:
                self.step_count_2 += 1


    def get_initial_positions(self,block,marginx,marginy,screen):
        # Gets the initial center positions
        self.speed = round(block)
        initial_center_x_1 = marginx + (block // 2)
        initial_center_y_1 = marginy + (block // 2)
        initial_center_x_2 = (screen.get_width() * 0.55) + (block // 2)
        initial_center_y_2 = marginy + (block // 2)

        return (initial_center_x_1, initial_center_y_1), (initial_center_x_2, initial_center_y_2)
    
    def check_colissions(self, obstacle, energy, robot_rect, robot_id, visited_energy):
        for obst in obstacle:
            if robot_rect.colliderect(obst):
                return True
        
        for eng in energy:
            if robot_rect.colliderect(eng[0]):
                if robot_id == 1:
                    self.energy_gained_1 += eng[1] + 1
                else:
                    self.energy_gained_2 += eng[1] + 1

                visited_energy.append(eng[0])

        return False
        