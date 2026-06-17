from sklearn.linear_model import LinearRegression

# primeiro paramerto da matriz recebe a cor, segundo o tipo do cambio e o terceiro  oestado
# automatico = [1,0] e manual = [0,1] 
# estado ruim = [0, 0, 1] medio = [0, 1, 0] bom = [1, 0, 0]
# ordem correta COR, CAMBIO, ESTADO
# tipo combustivel disel = [0, 0, 0, 1] comum = [0, 0, 1, 0] alcool = [0, 1, 0, 0] hibrido = [1, 0, 0 , 0]
# tem multimidia = [1, 0], nao = [0, 1]
cores = {
  "azul": [0, 0, 1, 0],
  "preto": [1, 0, 0, 0],
  "branco": [0, 1, 0, 0],
  "outra": [0, 0, 0, 1]
}

estados_carro = {
  "ruim": [0, 0, 1],
  "medio": [0, 1, 0],
  "bom": [1, 0, 0]      
}
tipo_comubstivel = {
  "hibrido": [1, 0, 0, 0],
  "alcool": [0, 1, 0, 0],
  "comum": [0, 0, 1, 0],
  "diesel": [0, 0, 0, 1]
}
multimidia = {
  "sim": [1, 0],
  "nao": [0, 1]
}
roupas = {
  "calça": [0, 0 , 0 , 0, 0, 0, 0, 0, 1 ,0]
}
X = [
  [*cores["azul"], *estados_carro["bom"], *tipo_comubstivel["diesel"], *multimidia["sim"]],
  [*cores["branco"], *estados_carro["ruim"], *tipo_comubstivel["alcool"], *multimidia["nao"]],
  [*cores["preto"], *estados_carro["medio"], *tipo_comubstivel["hibrido"], *multimidia["sim"]],
  [*cores["outra"], *estados_carro["ruim"], *tipo_comubstivel["alcool"], *multimidia["nao"]]
]

y = [
  73000,
  42600,
  85100,
  32000
]

modelo = LinearRegression()

modelo.fit(X, y)
novo_carro = [[*cores['azul'], *estados_carro['ruim'], *tipo_comubstivel['alcool'], *multimidia['sim']]]
previsao = modelo.predict(novo_carro)
preco = previsao[0]
print(f"A escolha é: R$ {preco:.2f}")


