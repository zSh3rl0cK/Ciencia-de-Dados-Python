import pandas as pd
import numpy as np

# Questão 1: Criar as Series
seriesAno1 = pd.Series({'Java': 16.25, 'C': 16.04, 'Python': 9.85})
seriesAno2 = pd.Series({'C': 16.21, 'Python': 12.12, 'Java': 11.68})

# Questão 2: Porcentagem total no mercado em cada ano
print(f"Porcentagem do mercado no ano 1: {seriesAno1.sum()}")
print(f"Porcentagem do mercado no ano 2: {seriesAno2.sum()}  \n")

# Questão 3: Crescimento / declínio de cada linguagem
crescimento = seriesAno2 - seriesAno1
print(f"Crescimento/Declínio do Ano 1 para Ano 2:\n{crescimento}\n")

# Questão 4: Mostrar apenas linguagens que cresceram
print(f"Linguagens que tiveram crescimento:\n{crescimento[crescimento > 0]}\n")

# Questão 5: Projeção para os próximos 2 anos
projecao = seriesAno2 + 2 * crescimento
print(f"Projeção para os próximos 2 anos:\n{projecao}\n")

print(f"Linguagem mais popular daqui a 2 anos:\n{projecao.nlargest(1)}\n")

# Questão 6:
np.random.seed(10)
df = pd.DataFrame(index=['A','B','C','D','E'],
                  columns=['W','X','Y','Z'],
                  data=np.random.randint(1, 50, size=(5,4)))

print(df, "\n")

# Questão 6: média dos elementos da coluna X menores que 30
mediaX = df['X'][df['X'] < 30].mean()
print(f"Média dos elementos da coluna X menores que 30: {mediaX}\n")

# Questão 7: média da linha D (usando loc) e soma da linha E (usando iloc)
mediaD = df.loc['D'].mean()
somaE = df.iloc[4].sum()
print(f"Média da linha D: {mediaD}")
print(f"Soma da linha E: {somaE}\n")

# Questão 8: slicing linhas A, C, E com colunas X e Y
linhasColunas = df.loc[['A','C','E'], ['X','Y']]
print("Slicing (linhas A, C, E e colunas X, Y):\n", linhasColunas, "\n")

# Soma dos elementos de cada linha e de cada coluna do slicing
print("Soma por linha:\n", linhasColunas.sum(axis=1), "\n")
print("Soma por coluna:\n", linhasColunas.sum(axis=0), "\n")
