import pygame
import random

class Energy:

    def __init__(self):
        self.color_small = (255, 255, 0)
        self.color_large = (0, 0, 255)

        self.quantity = 30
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
    
    def draw_energy(self, margin, screen, block, eng_packs):
        # Example: (2,2)
        block_width, block_height = block
        energy = []

        for x,y,z in eng_packs:
            start_x = (block_width * (x - 1)) + margin
            start_y = (block_height * (y - 1)) + margin
            if z == 5:
                eng_rect = pygame.draw.rect(screen, self.color_small, pygame.Rect(start_x,start_y, block_width, block_height))
                energy.append((eng_rect, z))
            if z == 10:
                eng_rect = pygame.draw.rect(screen, self.color_large, pygame.Rect(start_x,start_y, block_width, block_height))
                energy.append((eng_rect, z))
        return energy
    
    def remove_energy(self,energy_pos,visited_energy,margin,block):
        block_width, block_height = block
        corrected_visited_energy = []
        remaining_energy = []
        print(F"energy pos: {energy_pos}")
        print(f"VISITED: {visited_energy}")
        for rect in visited_energy:
            x,y = rect.topleft

            x_cord = ((x - margin) // block_width) + 1
            y_cord = ((y - margin) // block_height) + 1

            corrected_visited_energy.append((x_cord,y_cord))

        for pos in energy_pos:
            if pos[0] not in corrected_visited_energy[0] and pos[1] not in corrected_visited_energy[1]:
                remaining_energy.append(pos)
        print(f"Corrected energy: {corrected_visited_energy}")
        print(f"REMAINING: {remaining_energy}")
        return remaining_energy


