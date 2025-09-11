import numpy as np

ds = np.loadtxt("space.csv",
                delimiter=";",
                dtype="str",
                encoding="utf-8") # especificamente esse dataset é utf 8

# print(ds) Funciona

# colunas do dataset
print(ds[0, :])

# Calculando a média de uma missão espacial
# Slicing para extrair a coluna custo

ds_cost = ds[1:, 6]
# Transformando os valores em float
ds_cost = ds_cost.astype(float)
print(f"Em média custou: {ds_cost.mean()} milhões de dol")