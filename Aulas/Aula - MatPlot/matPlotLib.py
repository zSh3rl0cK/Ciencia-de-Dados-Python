import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# valores e função
x = np.array([1, 2, 3, 4, 5])
y = 2*x
y2 = x*x

# Explicando os eixos x e y
plt.xlabel('Valores de x')
plt.ylabel('Valores de y')

# criando a matriz de subplots, onde iremos traçar os gráficos separados - 1 linha 2 colunas 1
plt.subplot(1,2,1)
plt.plot(x,y,'*:b', linewidth=3, markersize=8)

plt.subplot(1,2,2)
plt.plot(x,y2,'s--r', linewidth=3, markersize=8)


# plotando o grafico junto
# plt.plot(x, y, '*:b', x,y2, 's--g', linewidth=3, markersize=8)
plt.show()

