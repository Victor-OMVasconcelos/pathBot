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
        self.frames_por_passo = frames_por_passo
        self.tamanho = tamanho
        self.inicio = (1, 1)
        self.fim = (tamanho, tamanho)
        self._caminho = None
        self._algoritmo = None
        self._obstaculos = None
        self._frame = 0

    # ------------------------------------------------------------------
    # Métodos públicos: um por algoritmo
    # ------------------------------------------------------------------
    def bfs(self, game, robot_id, marginx):
        self._executar(game, robot_id, marginx, "bfs", self._busca_bfs)

    def dfs(self, game):
        self._executar(game, "dfs", self._busca_dfs)

    def a_star(self, game, robot_id, marginx):
        self._executar(game,robot_id, marginx, "a_star", self._busca_a_star)

    # ------------------------------------------------------------------
    # Controle de movimento
    # ------------------------------------------------------------------
    def _executar(self, game, robot_id, marginx, nome, busca):
        # Recalcula se trocou de algoritmo ou se o jogo foi resetado
        # (reset_game gera uma nova lista de obstáculos)
        if self._algoritmo != nome or self._obstaculos is not game.obstacles:
            self._algoritmo = nome
            self._obstaculos = game.obstacles
            self._caminho, self.celulas_visitadas = busca(set(game.obstacles))
            self._frame = 0
            if self._caminho is None:
                print(f"[{nome}] Nenhum caminho encontrado até a saída.")
            else:
                print(f"[{nome}] Caminho com {len(self._caminho) - 1} passos: {self._caminho}")

        if not self._caminho or len(self._caminho) < 2:
            return

        self._frame += 1
        if self._frame < self.frames_por_passo:
            return
        self._frame = 0

        atual = self._celula_do_robo(game, robot_id, marginx)

        if atual not in self._caminho:
            return
        i = self._caminho.index(atual)
        if i + 1 >= len(self._caminho):
            return
        proximo = self._caminho[i + 1]
        direcao = self.DIRECOES[(proximo[0] - atual[0], proximo[1] - atual[1])]

        if robot_id == 1:
            energy_rect = game.energy_rect_1
        else:
            energy_rect = game.energy_rect_2

        game.robot.move(
            game.screen,
            game.obstacle_rect,
            energy_rect,
            robot_id,
            **{direcao: True},
        )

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

    # ------------------------------------------------------------------
    # Algoritmos (grid 1..10, obstáculos = set de (x, y))
    # ------------------------------------------------------------------
    def _vizinhos(self, celula, obstaculos):
        x, y = celula
        for dx, dy in self.DIRECOES:
            nx, ny = x + dx, y + dy
            if 1 <= nx <= self.tamanho and 1 <= ny <= self.tamanho and (nx, ny) not in obstaculos:
                yield (nx, ny)

    def _reconstruir(self, pais, fim):
        caminho = [fim]
        while pais[caminho[-1]] is not None:
            caminho.append(pais[caminho[-1]])
        return caminho[::-1]

    def _busca_bfs(self, obstaculos):
        fila = deque([self.inicio])
        pais = {self.inicio: None}
        visitados = set()

        while fila:
            atual = fila.popleft()
            visitados.add(atual)

            if atual == self.fim:
                return self._reconstruir(pais, atual), len(visitados)

            for viz in self._vizinhos(atual, obstaculos):
                if viz not in pais:
                    pais[viz] = atual
                    fila.append(viz)

        return None, len(visitados)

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

    def _busca_a_star(self, obstaculos):
        def h(c):
            return abs(c[0] - self.fim[0]) + abs(c[1] - self.fim[1])

        abertos = [(h(self.inicio), 0, self.inicio)]
        pais = {self.inicio: None}
        custo = {self.inicio: 0}
        visitados = set()

        while abertos:
            _, g, atual = heapq.heappop(abertos)

            if g > custo[atual]:
                continue

            visitados.add(atual)

            if atual == self.fim:
                return self._reconstruir(pais, atual), len(visitados)

            for viz in self._vizinhos(atual, obstaculos):
                novo = g + 1

                if novo < custo.get(viz, float("inf")):
                    custo[viz] = novo
                    pais[viz] = atual
                    heapq.heappush(abertos, (novo + h(viz), novo, viz))

        return None, len(visitados)
