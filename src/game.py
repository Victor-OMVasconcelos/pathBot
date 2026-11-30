import pygame

from maze import Maze
from robot import Robot 
from objects import Objects
from energy import Energy, ENERGIA_INICIAL
from pathfinding import PathFinder
from visual import Visual, FUNDO, ACENTO, NOME

class Game:
    def __init__(self):
        self.black = (0, 0, 0)
        self.blue = FUNDO
        self.menu = True
        self.running = False
        self.game_over = False
        self.celulas_visitadas = 0
        self.fast_forward = False
        self.last_robot_positions = None
        self.both_idle_since = None
        pygame.init()

        screen_info = pygame.display.Info()
        self.window_width = screen_info.current_w
        self.window_height = screen_info.current_h
        self.block = self.get_block_size()
        self.margin_x = self.window_width * 0.05
        # Espaço em cima para o cabeçalho de cada robô e embaixo para a legenda
        self.margin_y = int(self.window_height * 0.21)
        self.robot_1_finished = False
        self.robot_2_finished = False
        self.robot_1_failed = False
        self.robot_2_failed = False
        self.robot_1_wins = 0
        self.robot_2_wins = 0
        self.draws = 0
        self.screen = pygame.display.set_mode((self.window_width, self.window_height))
        self.title_font = pygame.font.Font(None,72)
        self.font = pygame.font.Font(None, 36)
        self.hover_font = pygame.font.Font(None, 48)
        self.clock = pygame.time.Clock()
        
        pygame.display.set_caption("Game Window")
        self.over_title = ""

        self.maze = Maze()
        self.robot = Robot()
        self.robot.ajustar_tamanho(self.block)
        self.visual = Visual(self.block)
        self.maze.end_rects(self.block, self.margin_x, self.margin_y, self.window_width)
        self.objects = Objects()
        self.energy = Energy()
        # Initialize the pathfinder with the desired frames per step and size of the grid
        self.pathfinder_1 = PathFinder(frames_por_passo=15, tamanho=10)
        self.pathfinder_2 = PathFinder(frames_por_passo=15, tamanho=10) 

        self.robot.initial_pos_1, self.robot.initial_pos_2 = self.robot.get_initial_positions(
            self.block,self.margin_x,self.margin_y,self.screen
        )
        self.robot.robot_rect_1.center = self.robot.initial_pos_1
        self.robot.robot_rect_2.center = self.robot.initial_pos_2

        self.obstacles = self.objects.obstacle_generator()
        self.energy_pos = self.energy.energy_generator(self.obstacles)

        self.energy_pos_1 = self.energy_pos.copy()
        self.energy_pos_2 = self.energy_pos.copy()


    def start(self):
        while self.menu or self.game_over or self.running:
            mouse_pos = pygame.mouse.get_pos()
            self.handle_events()

            if self.menu:
                self.screen.fill(self.blue)

                # Title
                menu_title = self.title_font.render(f"Pathbot", True, ACENTO[2])
                title_rect = menu_title.get_rect()
                title_rect.center = (self.window_width // 2, self.window_height // 4)
                self.screen.blit(menu_title, title_rect)

                # Start button
                menu_start = self.font.render(f"Start", True, (120, 120, 120))
                start_rect = menu_start.get_rect()
                start_rect.center = (self.window_width // 2, self.window_height // 2)

                menu_start_hover = self.hover_font.render(f"Start", True, (255, 255, 255))
                self.start_hover_rect = menu_start_hover.get_rect()
                self.start_hover_rect.center = (self.window_width // 2, self.window_height // 2)

                if start_rect.collidepoint(mouse_pos):
                    self.screen.blit(menu_start_hover, self.start_hover_rect)
                else:
                    self.screen.blit(menu_start, start_rect)

                # Quit button
                menu_quit = self.font.render(f"Quit", True, (120, 120, 120))
                quit_rect = menu_quit.get_rect()
                quit_rect.center = (self.window_width // 2, self.window_height // 1.5)

                menu_quit_hover = self.hover_font.render(f"Quit", True, (255, 255, 255))
                self.quit_hover_rect = menu_quit_hover.get_rect()
                self.quit_hover_rect.center = (self.window_width // 2, self.window_height // 1.5)

                if quit_rect.collidepoint(mouse_pos):
                    self.screen.blit(menu_quit_hover, self.quit_hover_rect)
                else:
                    self.screen.blit(menu_quit, quit_rect)

            if self.game_over:
                mouse_pos = pygame.mouse.get_pos()
                self.handle_events()

                self.screen.fill(self.blue)

                # Game over
                title_rect = self.over_title.get_rect()
                title_rect.center = (self.window_width // 2, self.window_height // 4)
                self.screen.blit(self.over_title, title_rect)

                # Robot 1 results
                robot_1_title = self.font.render(NOME[1], True, ACENTO[1])
                robot_1_title_rect = robot_1_title.get_rect()
                robot_1_title_rect.center = (self.window_width // 4, self.window_height // 3)
                self.screen.blit(robot_1_title, robot_1_title_rect)

                robot_1_status = "Alcançou a saída!" if self.robot_1_finished else "Não alcançou a saída"
                robot_1_results = [
                    robot_1_status,
                    f"Passos realizados: {self.robot.step_count_1}",
                    f"Células visitadas: {self.pathfinder_1.celulas_visitadas}",
                    f"Energia restante: {self.energy.quantity_1}"
                ]

                for i, result in enumerate(robot_1_results):
                    text = self.font.render(result, True, (255, 255, 255))
                    text_rect = text.get_rect()
                    text_rect.center = (self.window_width // 4, self.window_height // 2 + i * 40)
                    self.screen.blit(text, text_rect)


                # Robot 2 results
                robot_2_title = self.font.render(NOME[2], True, ACENTO[2])
                robot_2_title_rect = robot_2_title.get_rect()
                robot_2_title_rect.center = (self.window_width * 3 // 4, self.window_height // 3)
                self.screen.blit(robot_2_title, robot_2_title_rect)

                robot_2_status = "Alcançou a saída!" if self.robot_2_finished else "Não alcançou a saída"
                robot_2_results = [
                    robot_2_status,
                    f"Passos realizados: {self.robot.step_count_2}",
                    f"Células visitadas: {self.pathfinder_2.celulas_visitadas}",
                    f"Energia restante: {self.energy.quantity_2}"
                ]

                for i, result in enumerate(robot_2_results):
                    text = self.font.render(result, True, (255, 255, 255))
                    text_rect = text.get_rect()
                    text_rect.center = (self.window_width * 3 // 4, self.window_height // 2 + i * 40)
                    self.screen.blit(text, text_rect)

                # Replay button
                replay = self.font.render(f"Replay", True, (120, 120, 120))
                replay_rect = replay.get_rect()
                replay_rect.center = (self.window_width // 2, self.window_height * 0.78)

                replay_hover = self.hover_font.render(f"Replay", True, (255, 255, 255))
                self.replay_hover_rect = replay_hover.get_rect()
                self.replay_hover_rect.center = (self.window_width // 2, self.window_height * 0.78)

                if replay_rect.collidepoint(mouse_pos):
                    self.screen.blit(replay_hover, self.replay_hover_rect)
                else:
                    self.screen.blit(replay, replay_rect)

                # Return to menu button
                return_menu = self.font.render(f"Return to main menu", True, (120, 120, 120))
                return_rect = return_menu.get_rect()
                return_rect.center = (self.window_width // 2, self.window_height * 0.88)

                return_menu_hover = self.hover_font.render(f"Return to main menu", True, (255, 255, 255))
                self.return_hover_rect = return_menu_hover.get_rect()
                self.return_hover_rect.center = (self.window_width // 2, self.window_height * 0.88)

                if return_rect.collidepoint(mouse_pos):
                    self.screen.blit(return_menu_hover, self.return_hover_rect)
                else:
                    self.screen.blit(return_menu, return_rect)

            if self.running:
                # Each frame redraws the background, gets robot position, redraws grid and then redraws robot
                # Retângulos de colisão (obstáculos e pacotes de energia)
                self.obstacle_rect = self.objects.obstacle_rects(
                    self.margin_x,
                    self.margin_y,
                    self.screen,
                    self.block,
                    self.obstacles
                )
                self.energy_rect_1 = self.energy.energy_rects(
                    self.margin_x,
                    self.margin_y,
                    self.block,
                    self.energy_pos_1
                )

                self.energy_rect_2 = self.energy.energy_rects(
                    self.window_width * 0.55,
                    self.margin_y,
                    self.block,
                    self.energy_pos_2
                )
                self.handle_events()
                self.pathfinder_1.bfs(self, 1, self.margin_x) #Execute the pathfinding algorithm to move the robot automatically
                self.pathfinder_2.a_star(self, 2, self.window_width * 0.55)
                # Check if both robots are idle
                current_positions = (
                    self.robot.robot_rect_1.center,
                    self.robot.robot_rect_2.center
                )

                if current_positions == self.last_robot_positions:

                    if self.both_idle_since is None:
                        self.both_idle_since = pygame.time.get_ticks()

                    else:
                        timeout = 500 if self.fast_forward else 2000

                        if pygame.time.get_ticks() - self.both_idle_since >= timeout:
                            self.reset_game()

                else:
                    self.last_robot_positions = current_positions
                    self.both_idle_since = None

                self.energy.quantity_1 += self.robot.energy_gained_1
                self.energy.quantity_2 += self.robot.energy_gained_2
                self.robot.energy_gained_1 = 0
                self.robot.energy_gained_2 = 0
                self.energy_pos_1 = self.energy.remove_energy(
                    self.energy_pos_1,
                    self.robot.visited_energy_1,
                    self.margin_x,
                    self.margin_y,
                    self.block
                )

                self.energy_pos_2 = self.energy.remove_energy(
                    self.energy_pos_2,
                    self.robot.visited_energy_2,
                    self.window_width * 0.55,
                    self.margin_y,
                    self.block
                )
                
                self.draw_match()
                self.robot.draw(self.screen)

                # Check if robots ran out of energy
                if self.energy.quantity_1 <= 0:
                    self.robot_1_failed = True

                if self.energy.quantity_2 <= 0:
                    self.robot_2_failed = True

                # Check if robots reached the exits
                chegou_1 = (self.robot.robot_rect_1.colliderect(self.maze.end_rect_1)
                            and not self.robot_1_finished)
                chegou_2 = (self.robot.robot_rect_2.colliderect(self.maze.end_rect_2)
                            and not self.robot_2_finished)

                # Vence quem chega primeiro; chegar no mesmo frame é empate (ninguém pontua)
                if chegou_1 and not chegou_2 and not self.robot_2_finished:
                    self.robot_1_wins += 1
                if chegou_2 and not chegou_1 and not self.robot_1_finished:
                    self.robot_2_wins += 1

                if chegou_1 and chegou_2:
                    self.draws += 1

                if chegou_1:
                    self.robot_1_finished = True
                if chegou_2:
                    self.robot_2_finished = True
    

                # Check if both robots have finished or failed
                if (self.robot_1_finished or self.robot_1_failed) and \
                (self.robot_2_finished or self.robot_2_failed):

                    if self.fast_forward:
                        self.reset_game()
                        self.running = True
                        self.game_over = False

                    else:
                        self.over_title = self.title_font.render(
                            "Jogo encerrado!", True, (144, 238, 144)
                        )
                        self.running = False
                        self.game_over = True
                    
            pygame.display.flip()
            self.clock.tick(60)

    def draw_match(self):
        # Desenha os dois tabuleiros com névoa, trilha, cabeçalhos e a legenda
        self.screen.fill(FUNDO)
        robos = (
            (1, self.margin_x, self.pathfinder_1, self.energy_pos_1, self.energy.quantity_1,
             self.robot.step_count_1, self.robot_1_wins, self.robot.robot_rect_1,
             self.robot_1_finished, self.robot_1_failed),
            (2, self.window_width * 0.55, self.pathfinder_2, self.energy_pos_2, self.energy.quantity_2,
             self.robot.step_count_2, self.robot_2_wins, self.robot.robot_rect_2,
             self.robot_2_finished, self.robot_2_failed),
        )
        for (robo_id, x0, pathfinder, energy_pos, energia, passos, vitorias,
             robot_rect, chegou, sem_energia) in robos:
            self.visual.desenhar_partida(
                self.screen, robo_id, x0, self.margin_y, self.obstacles, pathfinder,
                energy_pos, energia, ENERGIA_INICIAL, passos, vitorias,
                robot_rect, chegou, sem_energia and not chegou
            )

        # Empates no espaço entre os dois tabuleiros
        fim_cartao_1 = self.margin_x + self.block * 10.35
        inicio_cartao_2 = self.window_width * 0.55 - self.block * 0.35
        self.visual.desenhar_empates(
            self.screen, (fim_cartao_1 + inicio_cartao_2) / 2, self.margin_y, self.draws
        )

        fim_tabuleiro = self.margin_y + self.block * 10 + self.block * 0.35
        self.visual.desenhar_legenda(
            self.screen, self.margin_x, int((fim_tabuleiro + self.window_height) / 2)
        )

    def stop(self):
        self.running = False
        self.menu = False
        self.game_over = False

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.stop()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.stop()

                if event.key == pygame.K_r and not self.menu:
                    self.reset_game()
                    self.running = True
                    self.game_over = False
                    self.menu = False

                if event.key == pygame.K_f:
                    self.fast_forward = True

            if event.type == pygame.KEYUP:
                if event.key == pygame.K_f:
                    self.fast_forward = False

            if self.menu:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.start_hover_rect.collidepoint(event.pos):
                        self.running = True
                        self.menu = False
                    if self.quit_hover_rect.collidepoint(event.pos):
                        self.stop()

            if self.game_over:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if self.replay_hover_rect.collidepoint(event.pos):
                        self.reset_game()
                        self.running = True
                        self.game_over = False
                    if self.return_hover_rect.collidepoint(event.pos):
                        self.reset_game()
                        self.menu = True
                        self.game_over = False

            
    def get_block_size(self):
        # Gets the maze block size, 1/10 of the window (excluding margins)
        # Inteiro para o passo do robô (robot.speed) bater certinho com a grade
        maze_size = min(self.window_height * 0.66, self.window_width * 0.4)
        block = int(maze_size / 10)
        return block
    
    def reset_game(self):
        self.obstacles = self.objects.obstacle_generator()
        self.energy_pos = self.energy.energy_generator(self.obstacles)

        self.energy_pos_1 = self.energy_pos.copy()
        self.energy_pos_2 = self.energy_pos.copy()

        # Reset energy
        self.energy.quantity_1 = ENERGIA_INICIAL
        self.energy.quantity_2 = ENERGIA_INICIAL

        # Reset robot statistics
        self.robot.visited_energy_1 = []
        self.robot.visited_energy_2 = []

        self.robot.step_count_1 = 0
        self.robot.step_count_2 = 0

        self.robot.energy_gained_1 = 0
        self.robot.energy_gained_2 = 0

        # Reset robot positions
        self.robot.robot_rect_1.center = self.robot.initial_pos_1
        self.robot.robot_rect_2.center = self.robot.initial_pos_2

        # Reset completion states
        self.robot_1_finished = False
        self.robot_2_finished = False
        self.robot_1_failed = False
        self.robot_2_failed = False

        self.last_robot_positions = None
        self.both_idle_since = None