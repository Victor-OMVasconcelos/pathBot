import heapq
from collections import deque


class PathFinder:
    """
    Um método por algoritmo. Cada método deve ser chamado UMA VEZ POR FRAME
    dentro do bloco `if self.running:` do game.py (depois de obstacle_rect e
    energy_rect serem desenhados). Ex.:

        self.robot.draw(self.screen)
        self.pathfinder.bfs(self)

    Na primeira chamada o caminho é calculado; nas seguintes o robô anda
    uma casa a cada `frames_por_passo` frames usando o robot.move() já existente.
    """

    # Direções no grid: (dx, dy) -> nome do argumento em robot.move
    DIRECOES = {
        (1, 0): "right",
        (0, 1): "down",
        (-1, 0): "left",
        (0, -1): "up",
    }

    def __init__(self, frames_por_passo=15, tamanho=10):
        self._celulas_livres_conhecidas = set()
        self._obstaculos_conhecidos = set()
        self.frames_por_passo = frames_por_passo
        self.tamanho = tamanho
        self.inicio = (1, 1)
        self.fim = (tamanho, tamanho)
        self._caminho = None
        self._algoritmo = None
        self._obstaculos = None
        self._frame = 0

        self._pais = None
        self._visitados = None
        self._alvo = None
        self._rota_movimento = []
        self._concluido = False

        # BFS exploration state
        self._fila = None

        # A* exploration state
        self._abertos = []
        self._custo = {}

    # ------------------------------------------------------------------
    # Métodos públicos: um por algoritmo
    # ------------------------------------------------------------------
    def bfs(self, game, robot_id, marginx):
        self._obstaculos_conhecidos = set()
        self._celulas_livres_conhecidas = set()
        self._concluido = False
        if self._algoritmo != "bfs" or self._obstaculos is not game.obstacles:
            self._algoritmo = "bfs"
            self._obstaculos = game.obstacles

            self._fila = deque([self.inicio])
            self._pais = {self.inicio: None}
            self._visitados = set()
            self._alvo = None
            self._rota_movimento = []
            self._frame = 0
            self.celulas_visitadas = 0

        self._executar_bfs(game, robot_id, marginx)

    def dfs(self, game):
        self._executar(game, "dfs", self._busca_dfs)

    def a_star(self, game, robot_id, marginx):
        self._obstaculos_conhecidos = set()
        self._celulas_livres_conhecidas = set()
        if self._algoritmo != "a_star" or self._obstaculos is not game.obstacles:
            self._algoritmo = "a_star"
            self._obstaculos = game.obstacles

            self._abertos = [(self._heuristica(self.inicio), 0, self.inicio)]
            self._pais = {self.inicio: None}
            self._visitados = set()
            self._custo = {self.inicio: 0}
            self._alvo = None
            self._rota_movimento = []
            self._frame = 0
            self._concluido = False
            self.celulas_visitadas = 0

        self._executar_a_star(game, robot_id, marginx)


    def _celula_do_robo(self, game, robot_id, marginx):
        block = game.block

        if robot_id == 1:
            cx, cy = game.robot.robot_rect_1.center
        else:
            cx, cy = game.robot.robot_rect_2.center

        return (
            (cx - marginx) // block + 1,
            (cy - game.margin_y) // block + 1
        )

    def _heuristica(self, celula):
        return abs(celula[0] - self.fim[0]) + abs(celula[1] - self.fim[1])
    
    def _rota_na_arvore(self, atual, alvo):
        caminho_atual = []
        caminho_alvo = []

        celula = atual
        while celula is not None:
            caminho_atual.append(celula)
            celula = self._pais[celula]

        celula = alvo
        while celula is not None:
            caminho_alvo.append(celula)
            celula = self._pais[celula]

        ancestral_comum = next(
            celula for celula in caminho_atual
            if celula in caminho_alvo
        )

        parte_atual = caminho_atual[
            :caminho_atual.index(ancestral_comum) + 1
        ]

        parte_alvo = caminho_alvo[
            :caminho_alvo.index(ancestral_comum)
        ]

        rota = parte_atual + list(reversed(parte_alvo))

        return rota[1:]

    # ------------------------------------------------------------------
    # Algoritmos (grid 1..10, obstáculos = set de (x, y))
    # ------------------------------------------------------------------
    def _vizinhos(self, celula, obstaculos):
        x, y = celula

        for dx, dy in self.DIRECOES:
            nx, ny = x + dx, y + dy
            vizinho = (nx, ny)

            if vizinho in self._celulas_livres_conhecidas:
                yield vizinho

    def _detectar_vizinhos(self, game, celula):
        x, y = celula

        for dx, dy in self.DIRECOES:
            vizinho = (x + dx, y + dy)

            if not (1 <= vizinho[0] <= self.tamanho and
                    1 <= vizinho[1] <= self.tamanho):
                continue

            if vizinho in self._obstaculos_conhecidos:
                continue

            if vizinho in game.obstacles:
                self._obstaculos_conhecidos.add(vizinho)
            else:
                self._celulas_livres_conhecidas.add(vizinho)


    def _executar_bfs(self, game, robot_id, marginx):
        if game.robot_1_failed or game.robot_1_finished:
            return
        if self._concluido:
            return

        atual = self._celula_do_robo(game, robot_id, marginx)

        # Select the next cell to explore
        if self._alvo is None:

            if not self._fila:
                return

            self._alvo = self._fila.popleft()
            self._rota_movimento = self._rota_na_arvore(
                atual, self._alvo
            )

        # Move towards the selected cell
        if self._rota_movimento:

            self._frame += 1

            intervalo = 1 if game.fast_forward else self.frames_por_passo

            if self._frame < intervalo:
                return

            self._frame = 0

            proximo = self._rota_movimento[0]

            dx = proximo[0] - atual[0]
            dy = proximo[1] - atual[1]

            direcao = self.DIRECOES[(dx, dy)]

            if robot_id == 1:
                energy_rect = game.energy_rect_1
            else:
                energy_rect = game.energy_rect_2

            game.robot.move(
                game.screen,
                game.obstacle_rect,
                energy_rect,
                robot_id,
                **{direcao: True}
            )

            # Remove the cell only if the robot actually reached it
            novo_atual = self._celula_do_robo(game, robot_id, marginx)

            if novo_atual == proximo:
                self._rota_movimento.pop(0)

            return

        # The robot has arrived: explore this cell
        if self._alvo not in self._visitados:
            self._detectar_vizinhos(game, self._alvo)

            self._visitados.add(self._alvo)
            self.celulas_visitadas = len(self._visitados)

            if self._alvo == self.fim:
                self._concluido = True
                return

            for viz in self._vizinhos(self._alvo, self._obstaculos_conhecidos):

                if viz not in self._pais:
                    self._pais[viz] = self._alvo
                    self._fila.append(viz)

        self._alvo = None

    def _busca_dfs(self, obstaculos):
        pilha = [self.inicio]
        pais = {self.inicio: None}
        visitados = set()
        while pilha:
            atual = pilha.pop()
            if atual in visitados:
                continue
            visitados.add(atual)
            if atual == self.fim:
                return self._reconstruir(pais, atual)
            # reversed: a primeira direção da lista (direita) é explorada primeiro
            for viz in reversed(list(self._vizinhos(atual, obstaculos))):
                if viz not in visitados:
                    pais[viz] = atual
                    pilha.append(viz)
        return None


    def _executar_a_star(self, game, robot_id, marginx):
        if game.robot_2_failed or game.robot_2_finished:
            return
        if self._concluido:
            return

        atual = self._celula_do_robo(game, robot_id, marginx)

        # Select the next cell to explore
        if self._alvo is None:

            while self._abertos:
                _, g, celula = heapq.heappop(self._abertos)

                if g > self._custo[celula]:
                    continue

                if celula in self._visitados:
                    continue

                self._alvo = celula
                break

            if self._alvo is None:
                return

            self._rota_movimento = self._rota_na_arvore(
                atual, self._alvo
            )

        # Move towards the selected cell
        if self._rota_movimento:

            self._frame += 1

            intervalo = 1 if game.fast_forward else self.frames_por_passo

            if self._frame < intervalo:
                return

            self._frame = 0

            proximo = self._rota_movimento[0]

            dx = proximo[0] - atual[0]
            dy = proximo[1] - atual[1]

            direcao = self.DIRECOES[(dx, dy)]

            if robot_id == 1:
                energy_rect = game.energy_rect_1
            else:
                energy_rect = game.energy_rect_2

            game.robot.move(
                game.screen,
                game.obstacle_rect,
                energy_rect,
                robot_id,
                **{direcao: True}
            )

            novo_atual = self._celula_do_robo(
                game, robot_id, marginx
            )

            if novo_atual == proximo:
                self._rota_movimento.pop(0)

            return

        # The robot has arrived: explore this cell
        if self._alvo not in self._visitados:
            self._detectar_vizinhos(game, self._alvo)

            self._visitados.add(self._alvo)
            self.celulas_visitadas = len(self._visitados)

            if self._alvo == self.fim:
                print(
                    f"[A*] Exit found! Cells explored: "
                    f"{self.celulas_visitadas}"
                )
                self._concluido = True
                return

            for viz in self._vizinhos(
                self._alvo, self._obstaculos_conhecidos
            ):

                if viz in self._visitados:
                    continue

                novo = self._custo[self._alvo] + 1

                if novo < self._custo.get(viz, float("inf")):
                    self._custo[viz] = novo
                    self._pais[viz] = self._alvo

                    heapq.heappush(
                        self._abertos,
                        (novo + self._heuristica(viz), novo, viz)
                    )

        self._alvo = None
