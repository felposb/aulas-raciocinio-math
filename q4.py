A = {1, 2, 3, 4, 5, 6}
B = {2, 4, 6, 8, 10}

print(A | B)
print(A & B)
print(A - B)
print(B - A)
print(A ^ B)


U = {1,2,3,4,5,6,7,8,9,10}

print(U - A)
print(U - B)
print(U - ( A | B))
print(U - (A & B))