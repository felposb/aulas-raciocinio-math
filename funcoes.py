import matplotlib.pyplot as plt

def f(x):
    return x**3 - 2*x + 1

x = list(range(-10,10))
plt.plot(x, y, [f(i) for i in x], label="Linhas")
plt.grid()
plt.show()



def g(x):
    return x**2 - 4*x + 3 /2

x = list(range(-9, 9))
plt.plot(x, [g(i) for i in x], label="Linhas")
plt.grid()
plt.show()