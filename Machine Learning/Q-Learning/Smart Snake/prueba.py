import numpy as np

listas = (np.zeros(shape=(8,8),dtype=int))

paredes = []
for fila in range(8):
    paredes.append((fila,0))#Pared 1
for col in range(2,8):
    paredes.append((0,col))#Pared 2
for col in range(2,7):
    paredes.append((2,col))#Pared 3
    paredes.append((6,col))#Pared 5
    paredes.append((7,col))#Pared 6
for col in range(2,6):
    paredes.append((4,col))#Pared 4
for fila in range(1,5):
    paredes.append((fila,7))#Pared 7

for i in range(8):
    for j in range(8):
        if (i,j) in paredes:
            listas[i,j] = 1

print(listas)