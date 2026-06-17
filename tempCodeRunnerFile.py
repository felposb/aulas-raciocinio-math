from sklearn.linear_model import LinearRegression

# primeiro paramerto da matriz recebe a cor, segundo o tipo do cambio e o terceiro  oestado
# automatico = [1,0] e manual = [0,1] 
# estado ruim = [0, 0, 1] medio = [0, 1, 0] bom = [1, 0, 0]
# ordem correta COR, CAMBIO, ESTADO
# tipo combustivel disel = [0, 0, 0, 1] comum = [0, 0, 1, 0] alcool = [0, 1, 0, 0] hibrido = [1, 0, 0 , 0]
# tem multimidia = [1, 0], nao = [0, 1]
#
azul = 5
preto = 4
branco = 3

estado_ruim = 0, 1
estado_bom = 1, 0

diesel = 1 , 0, 0
alcool = 0, 1, 0
hibrido = 0, 0, 1
multimidia = 1, 0
sem_multimidia = 0 ,1
X = [
  [azul, estado_bom, diesel, multimidia],
  [branco, estado_ruim, alcool, sem_multimidia],
  [preto, estado_bom, hibrido, multimidia]
]

y = [
  23000,
  75600,
  65100,
  87500
]

modelo = LinearRegression()

modelo.fit(X, y)
previsao = modelo.predict([[azul, estado_bom, hibrido, sem_multimidia]])
preco = previsao[0]
print(f"A escolha é: R$ {preco:.2f}")


