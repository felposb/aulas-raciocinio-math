numero = [2, 4, 6, 22, 16]

print(all(n % 2 == 0 for n in numero))
print(any(n > 7 for n in numero))


## p: o cliente e culpado
## q: a faca estava na gaveta
## r: Jason pritchet viu a faca
## s: a faca esta la no dia 10 de out
## t: o martelo estava no celeiro

## p: O alarme  estava ligado
## q: a porta estava trancada
## r: o vigia viu agluem entrar 


## p1 = alarma esta ligado
## p2 = porta esta trancada
## p3 = vigia viu alguem entrar
## = conclusao not(p)


## p = entregou o trabalho
## q = nome na lista
## r = prof registra falta
## s = secretaria recebe arquivo

n = 13 

print(bin(n))
print(int('1101', 2))
print(int('10111', 2))
n = 52
print(bin(n))

n = '2af3'
convert_int = int(n, 16)
print(hex(convert_int))
n =10110
print(bin(n))
print(hex(31))
n = 'A7'
convert_int = int(n, 16)
print(hex(convert_int)) 


n = int(input('insira um nome: '))

print(bin(n))
print(hex(n))