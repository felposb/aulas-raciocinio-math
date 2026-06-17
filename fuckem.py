from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeClassifier


#Temperatura
X = [
  [10],
  [5],
  [-1]
]

y = [
  "Casaco",
  "Casaco de puff",
  "Dois casacos"
]

modelo = DecisionTreeClassifier()

modelo.fit(X, y)

previsao = modelo.predict([[60]])
print('Escolha: ', previsao)