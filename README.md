# pathBot
Projeto que utiliza algoritmos de pathfinding para desenvolver um robô capaz de navegar autonomamente por um labirinto e encontrar sua saída.

## Instalação

1. Crie um novo ambiente python:
    python -m venv .venv

2. Ative:
    .venv\Scripts\activate

    Troubleshooting: Se a execução de scripts estiver desabilitada no seu sistema.
        Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

3. Instale dependências:
    pip install pygame

    Troubleshooting: Se ocorrer um erro ao compilar o wheel do Pygame.
        python -m pip install pygame-ce

4. Execute o projeto:
   python main.py
