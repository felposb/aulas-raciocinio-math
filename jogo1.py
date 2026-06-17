def criar_tabuleiro():
    return [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "]
    ]

def mostrar_tabuleiro(tabuleiro):
    print("\n    0   1   2")
    print("  +---+---+---+")
    for i in range(3):
        print(f"{i} | {tabuleiro[i][0]} | {tabuleiro[i][1]} | {tabuleiro[i][2]} |")
        print("  +---+---+---+")

def jogada_valida(tabuleiro, linha, coluna):
    # Verifica se a posição está dentro do limite do tabuleiro
    if linha < 0 or linha > 2 or coluna < 0 or coluna > 2:
        return False
    # Verifica se a célula já está ocupada
    if tabuleiro[linha][coluna] != " ":
        return False
    return True

def verificar_vitoria(tabuleiro, jogador):
    # Verificar linhas e colunas simultaneamente
    for i in range(3):
        if all([tabuleiro[i][j] == jogador for j in range(3)]) or \
           all([tabuleiro[j][i] == jogador for j in range(3)]):
            return True

    # Verificar diagonal principal
    if tabuleiro[0][0] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][2] == jogador:
        return True
    
    # Verificar diagonal secundária
    if tabuleiro[0][2] == jogador and tabuleiro[1][1] == jogador and tabuleiro[2][0] == jogador:
        return True
        
    return False

def verificar_empate(tabuleiro):
    for linha in tabuleiro:
        if " " in linha:
            return False
    return True

def alternar_jogador(jogador_atual):
    return "O" if jogador_atual == "X" else "X"

def jogar():
    tabuleiro = criar_tabuleiro()
    jogador_atual = "X"
    
    print("=== JOGO DA VELHA ===")
    print("As posições vão de 0 até 2.")

    while True:
        mostrar_tabuleiro(tabuleiro)
        print(f"\nJogador {jogador_atual}, é a sua vez.")
        
        try:
            linha = int(input("Digite a linha (0-2): "))
            coluna = int(input("Digite a coluna (0-2): "))
        except ValueError:
            print("\nErro: Digite apenas números!")
            continue

        if not jogada_valida(tabuleiro, linha, coluna):
            print("\nJogada inválida ou posição ocupada. Tente novamente.")
            continue

        tabuleiro[linha][coluna] = jogador_atual

        if verificar_vitoria(tabuleiro, jogador_atual):
            mostrar_tabuleiro(tabuleiro)
            print(f"\nParabéns! O jogador {jogador_atual} venceu!")
            break

        if verificar_empate(tabuleiro):
            mostrar_tabuleiro(tabuleiro)
            print("\nO jogo terminou em empate!")
            break

        jogador_atual = alternar_jogador(jogador_atual)

if __name__ == "__main__":
    jogar()