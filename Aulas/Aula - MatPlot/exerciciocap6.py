import matplotlib.pyplot as plt
import pandas as pd

# ================================
# Exercício 1
# Taxa de Natalidade x Mortalidade
# ================================

# Carregando o dataset de países
dfPaises = pd.read_csv("paises.csv", delimiter=";")

# Filtrando apenas os países da América do Norte
dfAmericaNorte = dfPaises[dfPaises["Region"].str.contains("NORTHERN AMERICA", case=False)]

# Plotando gráfico de linhas com Birthrate e Deathrate
plt.figure(figsize=(8,5))
plt.plot(dfAmericaNorte["Country"], dfAmericaNorte["Birthrate"], marker="o", label="Taxa de Natalidade (Birthrate)")
plt.plot(dfAmericaNorte["Country"], dfAmericaNorte["Deathrate"], marker="o", label="Taxa de Mortalidade (Deathrate)")

plt.xlabel("Países da América do Norte")
plt.ylabel("Taxa (%)")
plt.title("Taxa de Natalidade e Mortalidade - América do Norte")
plt.legend()
plt.show()


# ================================
# Exercício 2
# Empresas espaciais EUA x China
# ================================

# Carregando dataset de missões espaciais
dfSpace = pd.read_csv("space.csv", delimiter=";")

# Filtrando por EUA e China
empresasUSA = dfSpace[dfSpace["Location"].str.contains("USA", case=False)]["Company Name"].unique()
empresasChina = dfSpace[dfSpace["Location"].str.contains("China", case=False)]["Company Name"].unique()

# Contando quantas empresas diferentes cada país possui
qtdUSA = len(empresasUSA)
qtdChina = len(empresasChina)

# Plotando gráfico em barras
plt.bar(["EUA", "China"], [qtdUSA, qtdChina], color=["blue", "red"])
plt.title("Quantidade de Empresas Espaciais (EUA x China)")
plt.ylabel("Número de Empresas")
plt.show()


# ================================
# Exercício 3
# Missões Roscosmos - Sucesso x Falha
# ================================

# Filtrando apenas a empresa Roscosmos
dfRoscosmos = dfSpace[dfSpace["Company Name"].str.contains("Roscosmos", case=False)]

# Contando sucessos e falhas
qtdSucesso = len(dfRoscosmos[dfRoscosmos["Status Mission"] == "Success"])
qtdFalha = len(dfRoscosmos[dfRoscosmos["Status Mission"] == "Failure"])

# Plotando gráfico em torta
plt.pie([qtdSucesso, qtdFalha], labels=["Sucesso", "Falha"], autopct="%1.1f%%", colors=["green", "red"])
plt.title("Resultados das Missões da Roscosmos")
plt.show()
