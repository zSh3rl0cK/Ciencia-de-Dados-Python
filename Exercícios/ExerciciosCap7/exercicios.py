import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

# Lendo os datasets
dataset1 = pd.read_csv('airtravel.csv', delimiter=',', index_col='Date', parse_dates=True)
dataset2 = pd.read_csv('co2_emissions.csv', delimiter=',',  index_col='Year', parse_dates=True)

dataset1['Passengers'] = dataset1['Passengers'].astype(float)
dataset1['Passengers'].plot(figsize=(8,6), title='Viagens aéreas por ano', xlabel='Date', ylabel='Passagerios', x_compat = True)
plt.show()

dataset2['CO2_Emissions'] = dataset2['CO2_Emissions'].astype(float)
dataset2['CO2_Emissions'].plot(figsize=(8,6), title='Emissões de C02 por ano', xlabel='Year', ylabel='Emissoes de C02', x_compat = True)
plt.show()

# Decompondo:
decompose1 = seasonal_decompose(dataset1['Passengers'], model='additive')
decomposed2 = seasonal_decompose(dataset2['CO2_Emissions'], model='additive')

decompose1.plot()
decomposed2.plot()

plt.tight_layout()
plt.show()

'''
Perguntas:
a. A série possui Tendência? Se sim, que tipo?
b. A série possui Sazonalidade? Se sim, qual o período que ela acontece?
c. A série apresenta um Ciclo? Se sim, por qual razão?

Análise série 1:

a. Sim, sua tendência, como observada na decomposição é crescente
b. Sim, há sazonalidade, o gráfico mostra picos consistentes no meio do ano e quedas no início do ano.
c. A primeira série não possui ciclo evidente

Análise série 2:
a. Sim, sua tendência, como observada na decomposição é decrescente
b. A série não possui sazonalidade significativa, como é visível na decomposição.
c. Sim, a série possui ciclos, que variam com um pico e logo em seguida um vale no gráfico, 
porém sem um intervalo de tempo definido.
'''