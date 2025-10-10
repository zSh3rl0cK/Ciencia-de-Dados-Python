import pandas as pd
import numpy as np
ds = pd.read_csv('paises.csv', delimiter=';')
print(ds)

print(ds.columns + "\n")

print(ds.head(2))
print(ds.tail(2))
print()

# todo: Adicionando nova coluna no dataset
# Criando coluna que mostra a % da população de cada pais em relação à população global

# Calculando a população global
somaPopulacao = ds['Population'].sum() # ou np.sum
print(f"{somaPopulacao}\n")

#Calculando a porcentagem da população de cada pais
populationPerc = ds['Population']/somaPopulacao
print(populationPerc)

# Adicionando a nova coluna
ds['PopulationPercent'] = populationPerc
print(ds)

# Todo: Criando uma nova versão do cdataset
ds.to_csv('paises2.csv', sep=';')

# Todo: agrupando por regiao
groupRegion = ds.groupby('Region')
print(groupRegion)
print(groupRegion.count()['Country'])
print(groupRegion.sum()['Country'])
print(groupRegion.sum()['Population'])

# Todo: Funções custmizadas no pandas
# Função que da um desconto de 10%
def tenPercent(x):
    return x*0.9

# Pegando a taxa de mortalidade do dataset
taxaMort = ds['Deathrate']

# Criando uma nova series descontando 10% da taxa de mortalidade
taxaMort2 = taxaMort.apply(tenPercent)
print(f"\n{taxaMort2}")

# Criando um novo dataframe apenas com as series
df2 = pd.concat([taxaMort, taxaMort2], axis=1)

# Mundando nomes colunas
df2.columns = ['Taxa de mortalidade', 'Taxa de mortalidade com desconto']
print(df2)

# Todo: Removendo linhas vazias ou preenchendo com um valor padrão

novoDataFrame = df2.dropna()
novoDataFrame = df2.fillna("nulo")
