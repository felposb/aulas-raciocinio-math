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

ano = {
  "superior_2020": [1, 0],
  "inferior_2020": [0, 1]
}
camera_re = {
  "sim" : [1, 0],
  "nao": [0, 1]
}
quantidade_rodagem = {
  "superior_100kKM": [0, 0, 0, 0, 0, 1],
  "inferior_50kKM": [0, 0, 0, 0, 1, 0],
  "inferior_30kKM": [0, 0, 0, 1, 0, 0],
  "inferior_10kKM": [0, 0, 1, 0 ,0 ,0],
  "inferior_1000KM": [0, 1, 0, 0, 0, 0],
  "novo": [1, 0, 0, 0, 0, 0]
}

motor = {
  "1.0": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1],
  "1.2": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
  "1.3": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
  "1.4": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
  "1.5": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
  "1.6": [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
  "1.8": [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
  "2.0": [0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
  "2.4": [0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
  "2.5": [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  "3.0": [0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  "3.5": [0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  "4.0": [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  "5.0": [0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  "6.0": [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
}
potencia = {
  "superior_250cv": [1, 0],
  "inferior_250": [0, 1]
}
tipo_direcao  = {
  "eletrica": [0, 1],
  "hidraulica": [1, 0]
}
  
X = [
  [*cores["azul"],   *estados_carro["bom"],   *tipo_comubstivel["diesel"],  *multimidia["sim"], *ano["superior_2020"], *camera_re["sim"], *quantidade_rodagem["inferior_30kKM"],   *motor["2.0"], *potencia["inferior_250"],*tipo_direcao["eletrica"]],
  [*cores["branco"], *estados_carro["ruim"],  *tipo_comubstivel["alcool"],  *multimidia["nao"], *ano["inferior_2020"], *camera_re["nao"], *quantidade_rodagem["superior_100kKM"],  *motor["1.0"], *potencia["inferior_250"],*tipo_direcao["hidraulica"]],
  [*cores["preto"],  *estados_carro["medio"], *tipo_comubstivel["hibrido"], *multimidia["sim"], *ano["superior_2020"], *camera_re["sim"], *quantidade_rodagem["inferior_10kKM"],   *motor["1.8"], *potencia["inferior_250"],*tipo_direcao["eletrica"]],
  [*cores["outra"],  *estados_carro["ruim"],  *tipo_comubstivel["comum"],   *multimidia["nao"], *ano["inferior_2020"], *camera_re["nao"], *quantidade_rodagem["superior_100kKM"],  *motor["1.4"], *potencia["inferior_250"],*tipo_direcao["hidraulica"]],
  [*cores["preto"],  *estados_carro["bom"],   *tipo_comubstivel["hibrido"], *multimidia["sim"], *ano["superior_2020"], *camera_re["sim"], *quantidade_rodagem["novo"],             *motor["3.0"], *potencia["superior_250cv"],*tipo_direcao["eletrica"]],
  [*cores["branco"], *estados_carro["medio"], *tipo_comubstivel["diesel"],  *multimidia["sim"], *ano["superior_2020"], *camera_re["sim"], *quantidade_rodagem["inferior_50kKM"],   *motor["2.4"], *potencia["inferior_250"],*tipo_direcao["eletrica"]],
  [*cores["azul"],   *estados_carro["medio"], *tipo_comubstivel["comum"],   *multimidia["nao"], *ano["inferior_2020"], *camera_re["nao"], *quantidade_rodagem["inferior_1000KM"],  *motor["1.6"], *potencia["inferior_250"],*tipo_direcao["hidraulica"]],
  [*cores["outra"],  *estados_carro["bom"],   *tipo_comubstivel["alcool"],  *multimidia["sim"], *ano["superior_2020"], *camera_re["nao"], *quantidade_rodagem["inferior_30kKM"],   *motor["1.5"], *potencia["inferior_250"],*tipo_direcao["eletrica"]],
  [*cores["preto"],  *estados_carro["bom"],   *tipo_comubstivel["diesel"],  *multimidia["sim"], *ano["superior_2020"], *camera_re["sim"], *quantidade_rodagem["inferior_10kKM"],   *motor["4.0"], *potencia["superior_250cv"],*tipo_direcao["eletrica"]],
  [*cores["branco"], *estados_carro["ruim"],  *tipo_comubstivel["comum"],   *multimidia["nao"], *ano["inferior_2020"], *camera_re["nao"], *quantidade_rodagem["superior_100kKM"],  *motor["1.2"], *potencia["inferior_250"],*tipo_direcao["hidraulica"]]
]

y = [
  93000,
  32000,
  88000,
  28000,
  180000,
  115000,
  47000,
  76000,
  260000,
  25000
]

modelo = LinearRegression()

modelo.fit(X, y)
novo_carro = [[
  *cores["azul"],
  *estados_carro["ruim"],
  *tipo_comubstivel["alcool"],
  *multimidia["sim"],
  *ano["inferior_2020"],
  *camera_re["nao"],
  *quantidade_rodagem["superior_100kKM"],
  *motor["1.0"],
  *potencia["inferior_250"],
  *tipo_direcao["hidraulica"]
]]
previsao = modelo.predict(novo_carro)
preco = previsao[0]
print(f"A escolha é: R$ {preco:.2f}")


