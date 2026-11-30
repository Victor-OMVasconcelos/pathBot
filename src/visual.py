import pygame

# Paleta
FUNDO = (14, 18, 28)
CARTAO = (22, 28, 42)
NEVOA = (31, 38, 56)
LIVRE = (56, 66, 92)
TEXTO = (230, 234, 242)
TEXTO_2 = (140, 150, 170)
OBSTACULO_VISTO = (214, 69, 80)
OBSTACULO_OCULTO = (58, 38, 50)
SAIDA = (74, 222, 128)
AMARELO = (250, 204, 21)
AZUL = (96, 165, 250)

ACENTO = {1: (251, 146, 60), 2: (45, 212, 191)}
NOME = {1: "Robô 1 · BFS", 2: "Robô 2 · A*"}
DESCRICAO = {
    1: "busca em largura, replaneja ao ver obstáculo",
    2: "busca guiada pela distância, replaneja ao ver obstáculo",
}

DIRECOES = ((1, 0), (0, 1), (-1, 0), (0, -1))


def misturar(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


class Visual:
    """Desenha a tela da partida: tabuleiros com névoa, trilha, cabeçalhos e legenda.

    Só desenha. As colisões continuam usando os retângulos de
    Objects.obstacle_rects, Energy.energy_rects e Maze.end_rects.
    """

    def __init__(self, block):
        self.block = block
        self.fonte_titulo = pygame.font.Font(None, int(block * 0.72))
        self.fonte_texto = pygame.font.Font(None, int(block * 0.47))
        self.fonte_pequena = pygame.font.Font(None, int(block * 0.375))
        self.fonte_celula = pygame.font.Font(None, int(block * 0.4))

    # ------------------------------------------------------------------
    def desenhar_partida(self, screen, robo_id, x0, y0, obstaculos, pathfinder,
                         energy_pos, energia, energia_inicial, passos, vitorias,
                         robot_rect, chegou, sem_energia):
        b = self.block
        lado = b * 10
        acento = ACENTO[robo_id]

        # Cartão de fundo
        topo = y0 - int(b * 2.6)
        cartao = pygame.Rect(x0 - int(b * 0.35), topo, lado + int(b * 0.7),
                             (y0 + lado + int(b * 0.35)) - topo)
        pygame.draw.rect(screen, CARTAO, cartao, border_radius=int(b * 0.28))

        self._cabecalho(screen, robo_id, x0, topo, lado, energia, energia_inicial,
                        passos, pathfinder.celulas_visitadas, vitorias,
                        chegou, sem_energia)
        self._tabuleiro(screen, x0, y0, obstaculos, pathfinder, acento)
        self._pacotes(screen, x0, y0, energy_pos)
        self._trilha(screen, x0, y0, pathfinder.trilha, acento, robot_rect.center)
        self._brilho(screen, robot_rect.center, acento)

    def desenhar_empates(self, screen, centro_x, y0, empates):
        b = self.block
        vs = self.fonte_titulo.render("VS", True, TEXTO_2)
        screen.blit(vs, vs.get_rect(center=(centro_x, y0 - int(b * 2.0))))
        numero = self.fonte_titulo.render(str(empates), True, TEXTO)
        screen.blit(numero, numero.get_rect(midtop=(centro_x, y0 - int(b * 1.4))))
        rotulo = self.fonte_pequena.render("EMPATES", True, TEXTO_2)
        screen.blit(rotulo, rotulo.get_rect(midtop=(centro_x, y0 - int(b * 0.82))))

    def desenhar_legenda(self, screen, x, y):
        itens = [
            (NEVOA, "não explorado"),
            (LIVRE, "visto pelo robô"),
            (OBSTACULO_OCULTO, "obstáculo ainda não visto"),
            (OBSTACULO_VISTO, "obstáculo descoberto"),
            (AMARELO, "+5 energia"),
            (AZUL, "+10 energia"),
        ]
        q = int(self.block * 0.25)
        for cor, texto in itens:
            pygame.draw.rect(screen, cor, (x, y - q // 2, q, q), border_radius=4)
            rotulo = self.fonte_pequena.render(texto, True, TEXTO_2)
            screen.blit(rotulo, rotulo.get_rect(midleft=(x + q + 8, y)))
            x += q + 8 + rotulo.get_width() + int(self.block * 0.9)

    # ------------------------------------------------------------------
    def _cabecalho(self, screen, robo_id, x0, topo, lado, energia, energia_inicial,
                   passos, celulas, vitorias, chegou, sem_energia):
        b = self.block
        acento = ACENTO[robo_id]

        y = topo + int(b * 0.28)
        screen.blit(self.fonte_titulo.render(NOME[robo_id], True, acento), (x0, y))
        screen.blit(self.fonte_pequena.render(DESCRICAO[robo_id], True, TEXTO_2),
                    (x0, y + int(b * 0.6)))

        # Selo de resultado
        if chegou or sem_energia:
            texto = "CHEGOU!" if chegou else "SEM ENERGIA"
            selo = self.fonte_texto.render(texto, True, (10, 20, 14) if chegou else TEXTO)
            area = selo.get_rect()
            area.inflate_ip(int(b * 0.44), int(b * 0.22))
            area.topright = (x0 + lado, y)
            pygame.draw.rect(screen, SAIDA if chegou else OBSTACULO_VISTO, area,
                             border_radius=int(b * 0.22))
            screen.blit(selo, selo.get_rect(center=area.center))

        # Barra de energia
        e = max(energia, 0)
        maximo = max(energia_inicial, e)
        bx, by = x0, topo + int(b * 1.38)
        bw, bh = int(b * 4.4), int(b * 0.31)
        pygame.draw.rect(screen, NEVOA, (bx, by, bw, bh), border_radius=bh // 2)
        if e:
            cor = SAIDA if e > 10 else AMARELO if e > 5 else OBSTACULO_VISTO
            pygame.draw.rect(screen, cor, (bx, by, max(int(bw * e / maximo), bh), bh),
                             border_radius=bh // 2)
        valor = self.fonte_texto.render(str(e), True, TEXTO)
        screen.blit(valor, valor.get_rect(midleft=(bx + bw + int(b * 0.18), by + bh // 2)))
        screen.blit(self.fonte_pequena.render("ENERGIA", True, TEXTO_2),
                    (bx, by + bh + int(b * 0.1)))

        # Números
        colunas = (("PASSOS", passos), ("CÉLULAS", celulas), ("VITÓRIAS", vitorias))
        for k, (rotulo, numero) in enumerate(colunas):
            cx = x0 + lado - int(b * 0.7) - (2 - k) * int(b * 1.5)
            n = self.fonte_titulo.render(str(numero), True, TEXTO)
            screen.blit(n, n.get_rect(midtop=(cx, topo + int(b * 1.2))))
            r = self.fonte_pequena.render(rotulo, True, TEXTO_2)
            screen.blit(r, r.get_rect(midtop=(cx, topo + int(b * 1.78))))

    def _tabuleiro(self, screen, x0, y0, obstaculos, pathfinder, acento):
        b = self.block
        visitados = pathfinder.visitados
        conhecidos = pathfinder.obstaculos_conhecidos

        vistas = set(visitados)
        for (x, y) in visitados:
            for dx, dy in DIRECOES:
                vistas.add((x + dx, y + dy))

        respiro = max(2, b // 16)
        for gx in range(1, 11):
            for gy in range(1, 11):
                celula = (gx, gy)
                area = pygame.Rect(x0 + (gx - 1) * b, y0 + (gy - 1) * b, b, b)

                if celula == (10, 10):
                    cor = SAIDA
                elif celula in obstaculos:
                    cor = OBSTACULO_VISTO if celula in conhecidos else OBSTACULO_OCULTO
                elif celula in visitados:
                    cor = misturar(LIVRE, acento, 0.28)
                elif celula in vistas:
                    cor = LIVRE
                else:
                    cor = NEVOA

                pygame.draw.rect(screen, cor, area.inflate(-respiro * 2, -respiro * 2),
                                 border_radius=int(b * 0.125))

                if celula == (10, 10):
                    texto = self.fonte_pequena.render("SAÍDA", True, (10, 40, 20))
                    screen.blit(texto, texto.get_rect(center=area.center))

    def _pacotes(self, screen, x0, y0, energy_pos):
        b = self.block
        for (x, y, valor) in energy_pos:
            centro = (x0 + (x - 0.5) * b, y0 + (y - 0.5) * b)
            cor = AMARELO if valor == 5 else AZUL
            pygame.draw.circle(screen, misturar(CARTAO, cor, 0.35), centro, b * 0.36)
            pygame.draw.circle(screen, cor, centro, b * 0.27)
            texto = self.fonte_celula.render(f"+{valor}", True, (20, 20, 30))
            screen.blit(texto, texto.get_rect(center=(centro[0], centro[1] + 1)))

    def _trilha(self, screen, x0, y0, trilha, acento, centro_robo):
        b = self.block
        pontos = [(x0 + (x - 0.5) * b, y0 + (y - 0.5) * b) for x, y in trilha]
        # A trilha termina onde o robô está agora (ele anda depois de registrar a célula)
        if pontos and pontos[-1] != centro_robo:
            pontos.append(centro_robo)
        if len(pontos) > 1:
            pygame.draw.lines(screen, acento, False, pontos, max(3, b // 13))
        for ponto in pontos[:-1]:
            pygame.draw.circle(screen, acento, ponto, max(3, b // 13))

    def _brilho(self, screen, centro, acento):
        b = self.block
        brilho = pygame.Surface((b * 2, b * 2), pygame.SRCALPHA)
        for raio in range(b, 0, -4):
            pygame.draw.circle(brilho, (*acento, int(70 * (1 - raio / b))), (b, b), raio)
        screen.blit(brilho, (centro[0] - b, centro[1] - b))
