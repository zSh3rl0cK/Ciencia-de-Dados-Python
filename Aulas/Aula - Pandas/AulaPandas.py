import pandas as pd
from pandas.core import series

# Todo: Exemplos Pandas Series: array unidimensional

# Necessário passar os indices e valores na criação de uma series
indices = ['a', 'b', 'c']
valores = [1, 2, 3]

series = pd.Series(data=valores, index=indices)
print(series)
print(type(series))

# Series usando um dicionario
dicionario = {'a': 1, 'b': 2, 'c': 3}
series1 = pd.Series(dicionario)

print(series1['a']) # Printando elemento

dic2 = {'a': 4, 'b': 5, 'f': 6}
series2= pd.Series(dic2)

# Operações entre series
print(series1 + series2) # soma apenas onde os indices forem iguais
print(series1 - series2, "\n") # subtração elemento a elemento

print(series1.add(series2, fill_value=0)) # fazendo soma elemento a elemento com valor padrao
print(series1.subtract(series2, fill_value=0)) # fazendo subtração elemento a elemento com valor Padrao

# Condicionais em Pandas
print(series1[series1 < 2])