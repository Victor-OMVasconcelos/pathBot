import pygame
import random

class Energy:

    def __init__(self):
        self.color_small = (255, 255, 0)
        self.color_large = (0, 0, 255)

        self.quantity_1 = 1000
        self.quantity_2 = 1000
        self.large_energy_pack = 10
        self.small_energy_pack = 5

    def energy_generator(self,obstacles):
        num_large_pack = 3
        num_small_pack = 5

        energy_pos = []
        invalid_pos = [(1,1), (10,10)] + obstacles
        for _ in range(1,num_small_pack + 1):
            energy = (random.randint(1,10),random.randint(1,10))
            while any(energy == pos[:2] for pos in energy_pos) or energy in invalid_pos:
                energy = (random.randint(1, 10), random.randint(1, 10))
            energy = energy + (self.small_energy_pack,)
            energy_pos.append(energy)

        for _ in range(1,num_large_pack + 1):
            energy = (random.randint(1,10),random.randint(1,10))
            while any(energy == pos[:2] for pos in energy_pos) or energy in invalid_pos:
                energy = (random.randint(1, 10), random.randint(1, 10))
            energy = energy + (self.large_energy_pack,)
            energy_pos.append(energy)

        return energy_pos
    
    def draw_energy(self, marginx,marginy, screen, block, eng_packs):
        # Example: (2,2)
        energy = []

        for x,y,z in eng_packs:
            start_x = (block * (x - 1)) + marginx
            start_y = (block * (y - 1)) + marginy

            if z == 5:
                color = self.color_small
            if z == 10:
                color = self.color_large
            eng_rect = pygame.draw.rect(
                screen, color,
                pygame.Rect(start_x, start_y, block, block)
            )

            energy.append((eng_rect, z))

        return energy
    
    def remove_energy(self,energy_pos,visited_energy,marginx, marginy, block):
        corrected_visited_energy = []
        remaining_energy = []

        for rect in visited_energy:
            x,y = rect.topleft

            x_cord = round((x - marginx) / block) + 1
            y_cord = round((y - marginy) / block) + 1

            corrected_visited_energy.append((x_cord,y_cord))

        for x,y,z in energy_pos:

            if (x,y) not in corrected_visited_energy:
                remaining_energy.append((x,y,z))

        return remaining_energy


