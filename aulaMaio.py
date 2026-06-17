A = {2, 5, 3, 4, 8 ,15, 10}

print(A, type(A))

B = {2,3,11,5,9}
C = {2,4,6,8, 10}
print(A | B)
print(A & B)
print(A - B)
print(B - A)
print(A ^ B)

pares = {x for x in range(1, 101) if x % 2 == 0}
mult3 = {x for x in range(1, 101) if x % 3 == 0}
print(pares & mult3)

resultado = (A | B) -C
print(resultado)