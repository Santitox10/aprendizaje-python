import random
import numpy as np
import os

#Grilla
alpha = 0.1 #Tasa de aprendizaje - Para alto, se valora más la información reciente (Más rapido-Menos estable)
gamma = 0.99 #Importancia de las recompensas futuras
epsilon = 0.2 #Probabilidad de tomar una acción aleatoria - En lugar del mejor valor Q
episodios = 501

dimensiones = (8,8)
estado_inicial = (0,1)
estado_objetivo = (7,7)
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


trampas = [(7,1),(1,6)]
acciones = [(0,1),(0,-1),(-1,0),(1,0)]

lista_estados = []

recompensa_objetivo = 10
penalizaciones = [-0.1,-0.3,-5] 
num_estados = dimensiones[0] * dimensiones[1] #Cuantas casillas
num_acciones = len(acciones)

Q = np.zeros(shape=(num_estados,num_acciones))


#Estado a Indice - Mas cómodo hacer con el numero de casilla
def estado_a_indice(estado):
    fil, col = estado
    return ((fil * dimensiones[1]) + col)

def indice_a_estado(indice,dimensiones):
    fila = indice // dimensiones[1]
    col = indice % dimensiones[1]
    return (fila,col)

def elegir_accion(estado):
    if random.uniform(0,1)<epsilon: #Devuelve accion aleatoria debido a epsilon
        return random.choice(range(num_acciones))
    else: #Devuelve el indice con la mejor acción posible de la tabla Q
        return np.argmax(Q[estado_a_indice(estado)])

def aplicar_accion(estado,accion_idx,cant_pasos,colisiones): #Estoy en tal estado y me muevo con tal accion
    accion = acciones[accion_idx]
    nuevo_estado = tuple(np.add(estado,accion))

    dist_actual = abs(estado[0] - estado_objetivo[0]) + abs(estado[1] - estado_objetivo[1])
    dist_nueva = abs(nuevo_estado[0] - estado_objetivo[0]) + abs(nuevo_estado[1] - estado_objetivo[1])
    delta = dist_actual - dist_nueva

    fil, col = nuevo_estado

    
    if nuevo_estado in trampas:
        return estado,penalizaciones[2],False, colisiones
    if nuevo_estado in paredes:
        colisiones += 1
        return estado,penalizaciones[1],False, colisiones
    if not(0 <= fil < dimensiones[0]) or not(0 <= col < dimensiones[1]):
        return estado,penalizaciones[1],False, colisiones
    if nuevo_estado == estado_objetivo:
        return nuevo_estado, recompensa_objetivo,True, colisiones

    r = penalizaciones[0] + 3 * delta - 0.1
    return nuevo_estado, r, False, colisiones

input('Pulse Enter para empezar el entrenamiento')
lista_politicas = []
lista_pasos = []
for episodio in range(episodios):
    terminado = False
    estado = estado_inicial
    pasos = 0
    colisiones = 0
    
    while not terminado:
        estado_idx = estado_a_indice(estado)
        accion_idx = elegir_accion(estado)

        nuevo_estado, recompensa, terminado, colisiones = aplicar_accion(estado, accion_idx,pasos,colisiones)
        nuevo_estado_idx = estado_a_indice(nuevo_estado)

        Q[estado_idx, accion_idx] = Q[estado_idx, accion_idx] + alpha * (
            recompensa + gamma * np.max(Q[nuevo_estado_idx]) - Q[estado_idx, accion_idx]
        )
        pasos += 1
        estado = nuevo_estado
    if episodio % 100 == 0:
        politica = np.zeros(dimensiones,dtype=int)
        for i in range(dimensiones[0]):
            for j in range(dimensiones[1]):
                estado = (i,j)
                estado_idx = estado_a_indice(estado)
                mejor_accion = np.argmax(Q[estado_idx])
                politica[i,j] = mejor_accion
        lista_politicas.append(politica)
    
    lista_pasos.append(pasos)
    print(f'Vuelta {episodio}\nCantidad de pasos: {pasos}\nCantidad de Colisiones: {colisiones}')

print('\n\n\n\n')
for i,pol in enumerate(lista_politicas):
    print(f'Vuelta {i}')
    print(pol)
    print('0 derecha - 1 izquierda - 2 arriba - 3 abajo')
    print("\n\n")

print(lista_pasos)