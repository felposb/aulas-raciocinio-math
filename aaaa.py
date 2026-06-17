def criar_labirinto():
    
    return [
        ["#", "T", " ", " ", "#", "#", " ", " "],
        [" ", " ", " ", "#", " ", "#", " ", "#"],
        [" ", "#", " ", " ", " ", " ", " ", "#"],
        ["#", "#", "#", " ", "#", "#", " ", "#"],
        ["C", "#", " ", " ", "#", " ", " ", "#"],
        [" ", " ", " ", "#", " ", " ", "#", "#"],
        ["#", " ", "#", " ", " ", "#", " ", "#"],
        [" ", "#", "#", "X", "#", " ", "#", "#"]
    ]

def exibir_labirinto(labirinto):
    for i in range(8):
        print(f"| {labirinto[i][0]} | {labirinto[i][1]} | {labirinto[i][2]} | {labirinto[i][3]} | {labirinto[i][4]} | {labirinto[i][5]} | {labirinto[i][6]} | {labirinto[i][7]} |")

#Por enquanto vou manter a lógica, mas depois vou alterar para não ser indicado linha e coluna, mas sim pelo menos w, a, s ou d.
def movimento_valido(labirinto, linha, coluna):
    if linha < 0 or linha > 7 or coluna < 0 or coluna > 7:
        return False
    if labirinto[linha][coluna] == "#":
        return False
    return True

def verificar_vitoria(labirinto, jogador, chave_obtida):
    if labirinto[7][3] == jogador and chave_obtida == True:
        return True
    return False

def regras():
    return "====== REGRAS DO LABIRINTO ======\n1. O objetivo do jogo é que o jogador (T) chegue até a porta (X) do labirinto para vencer.\n2. Para  abrir a porta é necessário pegar a chave (C).\n3. Os movimentos válidos incluem: 'W' ou 'cima', 'S' ou 'baixo', 'A' ou 'esquerda' e 'D' ou 'direita'.\n4. Não é possível atravessar paredes, representadas por '#' e nem sair do labirinto.\n5. Além disso, se desejar sair antes do término do jogo, digite 'sair' ou '0'. Fique com o labirinto, BOM JOGO!\n"
    
    
def game():
    #Declarando 
    labirinto = criar_labirinto()
    jogador = labirinto[0][1]
    chave_obtida = False
    
    nome = input("\nDigite o nome do jogador: ")
    print(f"\nBEM-VINDO AO LABIRINTARTE, {nome}!\n")
    print(regras())
    
    #Declarar lista com os movimentos válidos para otimizar código e evitar a criação de um IF para cada movimento possível, como por exemplo: if comando == "w" or comando == "cima"...
    
    movimentos_validos = ["w", "a", "s", "d", "cima", "esquerda", "baixo", "direita"]
    
    #Usamos while True para manter o jogo rodando até que o jogador vença ou decida sair.
    while True:
        exibir_labirinto(labirinto)
        print("\nComandos válidos: (W/A/S/D ou cima/baixo/esquerda/direita) ou 'sair' ou '0' para encerrar o jogo!")
        
        comando = input("Digite o comando de movimento: ").lower()
        
        #Primeiro verifica se o comando informado está dentro dos movimentos válidos (lista de movimentos) e, além disso, verifica se o usuário não deseja sair.
        
        if comando not in movimentos_validos and comando != "sair":
            print("\nComando inválido: Por favor, digite um comando válido.\n")
            continue
        
        #Finaliza o jogo com base na decisão do usuário.
        if comando == "sair" or comando == "0":
            print("\nJogo finalizado!")
            break
        
        #Encontrar a posição atual do jogador no labirinto.
        for i in range(8):
            for j in range(8):
                if labirinto[i][j] == jogador:
                    linha_atual = i
                    coluna_atual = j
                    
        #Realizar a validação do movimento e atualizar a posição do jogador no labirinto.
        
        #Movimento para cima
        if comando == "w" or comando == "cima":
            nova_linha = linha_atual - 1
            
            if movimento_valido(labirinto, nova_linha, coluna_atual):
                labirinto[linha_atual][coluna_atual] = " "
                labirinto[nova_linha][coluna_atual] = jogador
                
                #Verifica se o jogador (T) pegou a chave para abrir a porta (X).
                if nova_linha == 4 and coluna_atual == 0:
                    chave_obtida = True
                    print("\nParabéns! Você pegou a chave (C)! Você já pode abrir a porta (X) para vencer o jogo! Vai nessa.\n")
                
                #Todas as vezes que um comando for válido, o jogo deve verificar se o jogador (T) alcançou a saída do labirinto (se venceu).
                
                if verificar_vitoria(labirinto, jogador, chave_obtida):
                    exibir_labirinto(labirinto)
                    print(f"Perfeito, {nome}! Você alcançou a saída do LABIRINTARTE. Você venceu o jogo. Parabéns!\n")
                    break
            else:
                print("\nMovimento inválido: Não é possível mover para CIMA neste momento! Por favor, tente novamente.\n")
                continue
        
        #Movimento para baixo
        elif comando == "s" or comando == "baixo":
            nova_linha = linha_atual + 1
            if movimento_valido(labirinto, nova_linha, coluna_atual):
                labirinto[linha_atual][coluna_atual] = " "
                labirinto[nova_linha][coluna_atual] = jogador
                
                if nova_linha == 4 and coluna_atual == 0:
                    chave_obtida = True
                    print("\nParabéns! Você pegou a chave (C)! Você já pode abrir a porta (X) para vencer o jogo! Vai nessa.\n")
                
                if verificar_vitoria(labirinto, jogador, chave_obtida):
                    exibir_labirinto(labirinto)
                    print(f"Perfeito, {nome}! Você alcançou a saída do LABIRINTARTE. Você venceu o jogo. Parabéns!\n")
                    break
            else:
                print("\nMovimento inválido: Não é possível mover para BAIXO neste momento! Por favor, tente novamente.\n")
                continue
        
        #Movimento para a esquerda
        if comando == "a" or comando == "esquerda":
            nova_coluna = coluna_atual - 1
            
            if movimento_valido(labirinto, linha_atual, nova_coluna):
                labirinto[linha_atual][coluna_atual] = " "
                labirinto[linha_atual][nova_coluna] = jogador
                
                if linha_atual == 4 and nova_coluna == 0:
                    chave_obtida = True
                    print("\nParabéns! Você pegou a chave (C)! Você já pode abrir a porta (X) para vencer o jogo! Vai nessa.\n")
                
                if verificar_vitoria(labirinto, jogador, chave_obtida):
                    exibir_labirinto(labirinto)
                    print(f"Perfeito, {nome}! Você alcançou a saída do LABIRINTARTE. Você venceu o jogo. Parabéns!\n")
                    break
            else:
                print("\nMovimento inválido: Não é possível mover para a ESQUERDA neste momento! Por favor, tente novamente.\n")
                continue
            
        #Movimento para a direita
        elif comando == "d" or comando == "direita":
            nova_coluna = coluna_atual + 1
            if movimento_valido(labirinto, linha_atual, nova_coluna):
                labirinto[linha_atual][coluna_atual] = " "
                labirinto[linha_atual][nova_coluna] = jogador
                
                if linha_atual == 4 and nova_coluna == 0:
                    chave_obtida = True
                    print("\nParabéns! Você pegou a chave (C)! Você já pode abrir a porta (X) para vencer o jogo! Vai nessa.\n")
                
                if verificar_vitoria(labirinto, jogador, chave_obtida):
                    exibir_labirinto(labirinto)
                    print(f"Perfeito, {nome}! Você alcançou a saída do LABIRINTARTE. Você venceu o jogo. Parabéns!\n")
                    break
            else:
                print("\nMovimento inválido: Não é possível mover para a DIREITA neste momento! Por favor, tente novamente.\n")
                continue

game()
