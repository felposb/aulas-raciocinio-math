from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# X = entradas
# [temperatura, chuva, vento]
# chuva: 0 = não, 1 = sim
# vento: 0 = fraco, 1 = forte

X = [
    [10, 0, 0],
    [10, 1, 0],
    [10, 1, 1],
    [15, 0, 0],
    [15, 1, 1],
    [20, 0, 0],
    [20, 1, 0],
    [20, 1, 1],
    [25, 0, 0],
    [25, 1, 0],
    [30, 0, 0],
    [30, 1, 1],
]

# y = respostas corretas
y = [
    "casaco",
    "casaco com guarda-chuva",
    "casaco corta-vento",
    "moletom",
    "moletom corta-vento",
    "camiseta",
    "camiseta com guarda-chuva",
    "moletom com guarda-chuva",
    "camiseta",
    "camiseta com guarda-chuva",
    "regata",
    "camiseta leve com guarda-chuva",
]

# separa treino e teste
X_treino, X_teste, y_treino, y_teste = train_test_split(
    X, y, test_size=0.3, random_state=1
)

# cria o modelo
modelo = DecisionTreeClassifier()

# treina com os dados de treino
modelo.fit(X_treino, y_treino)

# testa com dados que ele não viu
previsoes = modelo.predict(X_teste)

# mede quantas ele acertou
acuracia = accuracy_score(y_teste, previsoes)

print("Respostas reais:", y_teste)
print("Previsões da IA:", previsoes)
print("Acurácia:", acuracia)

# previsão nova
nova_situacao = [[18, 1, 1]]  # 18 graus, chovendo, vento forte

roupa = modelo.predict(nova_situacao)

print("Roupa recomendada:", roupa)