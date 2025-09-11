import numpy as np

# Slicing em Numpy arrays
mtz = np.arange(1, 10, 1).reshape(3,3)
print(mtz)

# Extraindo apenas uma linha
print(mtz[2])

# Extraindo apenas uma coluna (segunda e terceira - do indice 1 em diante)
print(mtz[:,1:])

# Condicionais no numpy arrau
print(mtz>5)
print(mtz[mtz>5])
print(mtz[mtz%2 == 0], "\n")

# Tratamento Textual
arr = np.array(["Tenma", "Alone", "Sasha", "Albafica", "Asmita", "Yuzuriha", "Rhadamantys"])
print(arr, "\n")

print(np.char.find(arr, "Al"))
print(np.char.find(arr, "ha") >= 0)

print(arr[np.char.find(arr, "ha") >= 0])