import random

max_n = 100
numero_secreto = random.randint(1, max_n)
tentativas = 0
acertou = False

print("Bem-vindo ao jogo adivinhe o numero!")
print(f"Temte adovomjar p mi,erp emtre 1 e {max_n}")
print("Para finalizar digite -")

while not acertou:
    palpite =  int(input('digite seu palpite: '))
    tentativas += 1

    if palpite == numero_secreto:
        print(f'Parabens voce acertou o numero era: {numero_secreto}')
        acertou = True
    elif palpite  == 0:
        print('Obrigado por jogar')
        break
    elif palpite < numero_secreto:
        print(f'o numero é maior vamos para {tentativas}')
    elif palpite > numero_secreto:
        print(f'o numero e menor vamo para {tentativas}')


    
