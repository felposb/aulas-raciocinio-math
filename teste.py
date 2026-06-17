C = {x for x in range(1, 51)}
A = {x for x in C if x % 2 == 0}
B = {x for x in C if x % 3 ==0}

print("Cliente que compraram ambos os produtos. ", A & B)
print("Clientes que comprariam apenas um produto", (A | B) - (A & B))
print("Clientes que não compraram nenhum produto", C - (A | B))

