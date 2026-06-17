## 1

C = {101,102,103,104,105,106,107,108} ## ID Clientes
A = {102,104,106,108, 109} ## Compraram produto A
B = {101,102,103,105,108} ## Compraram produto B

print("Compraram: ", A | B)
print("Compraram ambos produtos: ", A & B)
print("Compraram pelo menos um produto: ", A ^ B)
print("Clientes que compraram apenas o produto A: ", A)
print("Clientes que compraram nenhum produto", C - (A | B))
print("Clientes que compraram B mas nao A:", B - A)
print("Clientes que não estão na base de clientes mas aparecem em compras: ", (A | B) - C)


U = {-2, 1, 0, 1/2, 3/4, 2, 10/3, 4, -5}
resultado = [{x for x in U if x < 0},
            {x for x in U if x >= 1/2},
            {x for x in U if x**2 -4*x == 0},
            {x for x in U if -6 + 5 * x - x**2 > 0},
            {x for x in U if x**2 == 4},
            {x for x in U if 2*x - 10 > 1},
            {x for x in U if x**2 - 6 * x + 8 < 0},
            {x for x in U if x**2 == -4* x + 5}
]

print(resultado)

