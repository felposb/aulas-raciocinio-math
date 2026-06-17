u = [2,4,6]
v = [3,1,5]

soma = []

for i in range(len(v)):
    soma.append(v[i]*2)

print(soma)


a = [5,2,7,1]
b = [3,8,4,6]

soma_a_b = []

for i in range(len(a)):
    soma_a_b.append(a[i] + b[i])
print(soma_a_b)

subtracao = []

for i in range(len(a)):
    subtracao.append(a[i] - b[i])
print(subtracao)
k = 3
multiplicar = []
for i in range(len(a)):
    resultado = k * a[i] + k * b[i]
    multiplicar.append(resultado)
print(multiplicar)
a = []
for i in range(len(a)):
    produto = produto + a[i]* b[i]
    a.append(produto)
print(a)