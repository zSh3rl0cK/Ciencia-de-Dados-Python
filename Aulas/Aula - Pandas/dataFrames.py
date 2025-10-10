import numpy as np
import pandas as pd

np.random.seed(10)
df = pd.DataFrame(index=['A','B','C','D','E'],
                  columns=['W','X','Y','Z'],
                  data=np.random.randint(1, 50, size=(5,4)))

print(df, "\n")

# Fazendo slicing com iloc (padrão numpy -- indices numericos)
print(df.iloc[0:2,:], "\n")

# Fazendo slicing com loc
print(df.loc[['A', 'B'],['W','X', 'Y', 'Z']], "\n")