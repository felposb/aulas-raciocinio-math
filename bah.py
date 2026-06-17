import numpy as np


imagem = np.array([
  [0, 50, 100],
  [150,200,255],
  [30,80, 120]
])
nova = imagem + 20
nova = np.clip(nova, 0, 255)
print(nova)