import heapq
from collections import deque


class PathFinder:
    """
    Navegação com "névoa de guerra": o robô NÃO conhece o labirinto.
    A cada passo ele só enxerga as 4 células vizinhas, guarda na memória
    os obstáculos que já viu e decide o próximo passo com o que sabe.

    Um método por algoritmo, chamado UMA VEZ POR FRAME dentro do bloco
    `if self.running:` do game.py:

        self.pathfinder_1.dfs(self, 1, self.margin_x)
        self.pathfinder_2.a_star(self, 2, self.window_width * 0.55)

    - dfs:    explora fisicamente; entra no primeiro vizinho livre ainda
              não visitado e volta pelo mesmo caminho quando cai num beco.
    - bfs:    planeja o menor caminho até a saída supondo que tudo que ele
              ainda não viu está livre; replaneja quando descobre obstáculo.
    - a_star: igual ao bfs, mas planeja com A* (heurística de Manhattan).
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

        self._algoritmo = None
        self._obstaculos = None
        self._reiniciar_estado()

    # ------------------------------------------------------------------
    # Métodos públicos: um por algoritmo
    # ------------------------------------------------------------------
    def dfs(self, game, robot_id, marginx):
        self._executar(game, robot_id, marginx, "dfs", self._passo_dfs)

    def bfs(self, game, robot_id, marginx):
        self._executar(game, robot_id, marginx, "bfs", self._passo_bfs)

    def a_star(self, game, robot_id, marginx):
        self._executar(game, robot_id, marginx, "a_star", self._passo_a_star)

    # ------------------------------------------------------------------
    # O que o robô já sabe (usado pelo visual.py)
    # ------------------------------------------------------------------
    @property
    def visitados(self):
        return self._visitados

    @property
    def obstaculos_conhecidos(self):
        return self._obstaculos_conhecidos

    @property
    def trilha(self):
        return self._trilha

    # ------------------------------------------------------------------
    # Laço comum: sentir -> decidir -> andar uma casa
    # ------------------------------------------------------------------
    def _reiniciar_estado(self):
        self._obstaculos_conhecidos = set()
        self._visitados = set()   # células onde o robô realmente pisou
        self._trilha = []         # ordem das células por onde passou (para desenhar)
        self._pilha = []          # usada só pelo DFS (caminho de volta)
        self._frame = 0
        self._concluido = False
        self.celulas_visitadas = 0

    def _executar(self, game, robot_id, marginx, algoritmo, escolher_passo):
        # Labirinto novo (reset_game gera outra lista) ou outro algoritmo
        if self._algoritmo != algoritmo or self._obstaculos is not game.obstacles:
            self._algoritmo = algoritmo
            self._obstaculos = game.obstacles
            self._reiniciar_estado()

        if robot_id == 1:
            parado = game.robot_1_failed or game.robot_1_finished
        else:
            parado = game.robot_2_failed or game.robot_2_finished
        if parado or self._concluido:
            return

        self._frame += 1
        intervalo = 1 if game.fast_forward else self.frames_por_passo
        if self._frame < intervalo:
            return
        self._frame = 0

        atual = self._celula_do_robo(game, robot_id, marginx)
        self._sentir(game, atual)

        if atual == self.fim:
            self._concluido = True
            return

        proximo = escolher_passo(atual)
        if proximo is None:
            # Sem caminho possível: o robô para e o game.py reinicia por inatividade
            return

        dx = proximo[0] - atual[0]
        dy = proximo[1] - atual[1]
        energy_rect = game.energy_rect_1 if robot_id == 1 else game.energy_rect_2

        game.robot.move(
            game.screen,
            game.obstacle_rect,
            energy_rect,
            robot_id,
            **{self.DIRECOES[(dx, dy)]: True}
        )

    def _celula_do_robo(self, game, robot_id, marginx):
        block = game.block
        if robot_id == 1:
            cx, cy = game.robot.robot_rect_1.center
        else:
            cx, cy = game.robot.robot_rect_2.center
        return (
            int((cx - marginx) // block) + 1,
            int((cy - game.margin_y) // block) + 1
        )

    def _sentir(self, game, celula):
        """O robô marca onde pisou e enxerga só os 4 vizinhos."""
        self._visitados.add(celula)
        if not self._trilha or self._trilha[-1] != celula:
            self._trilha.append(celula)
        self.celulas_visitadas = len(self._visitados)
        for vizinho in self._vizinhos_no_grid(celula):
            if vizinho in game.obstacles:
                self._obstaculos_conhecidos.add(vizinho)

    def _vizinhos_no_grid(self, celula):
        x, y = celula
        for dx, dy in self.DIRECOES:
            vizinho = (x + dx, y + dy)
            if 1 <= vizinho[0] <= self.tamanho and 1 <= vizinho[1] <= self.tamanho:
                yield vizinho

    def _vizinhos_possiveis(self, celula):
        """Vizinhos que o robô acredita estarem livres (otimista)."""
        for vizinho in self._vizinhos_no_grid(celula):
            if vizinho not in self._obstaculos_conhecidos:
                yield vizinho

    def _heuristica(self, celula):
        return abs(celula[0] - self.fim[0]) + abs(celula[1] - self.fim[1])

    # ------------------------------------------------------------------
    # Estratégias: recebem a célula atual e devolvem a próxima (ou None)
    # ------------------------------------------------------------------
    def _passo_dfs(self, atual):
        if not self._pilha or self._pilha[-1] != atual:
            self._pilha.append(atual)

        for vizinho in self._vizinhos_possiveis(atual):
            if vizinho not in self._visitados:
                return vizinho

        # Beco sem saída: volta uma casa pelo caminho que veio
        self._pilha.pop()
        return self._pilha[-1] if self._pilha else None

    def _passo_bfs(self, atual):
        fila = deque([atual])
        pais = {atual: None}
        while fila:
            celula = fila.popleft()
            if celula == self.fim:
                return self._primeiro_passo(pais, celula)
            for vizinho in self._vizinhos_possiveis(celula):
                if vizinho not in pais:
                    pais[vizinho] = celula
                    fila.append(vizinho)
        return None

    def _passo_a_star(self, atual):
        abertos = [(self._heuristica(atual), 0, atual)]
        custo = {atual: 0}
        pais = {atual: None}
        while abertos:
            _, g, celula = heapq.heappop(abertos)
            if celula == self.fim:
                return self._primeiro_passo(pais, celula)
            if g > custo[celula]:
                continue
            for vizinho in self._vizinhos_possiveis(celula):
                novo = g + 1
                if novo < custo.get(vizinho, float("inf")):
                    custo[vizinho] = novo
                    pais[vizinho] = celula
                    heapq.heappush(
                        abertos, (novo + self._heuristica(vizinho), novo, vizinho)
                    )
        return None

    @staticmethod
    def _primeiro_passo(pais, destino):
        celula = destino
        while pais[celula] is not None and pais[pais[celula]] is not None:
            celula = pais[celula]
        return celula if pais[celula] is not None else None
