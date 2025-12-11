import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import random
import pygame
import time
import sys

pygame.mixer.init()
sonido_paso = pygame.mixer.Sound('Machine Learning/SARSA/sonido_paso.mp3')
sonido_paso.set_volume(0.5)
sonido_grito = pygame.mixer.Sound('Machine Learning/SARSA/grito.mp3')
sonido_grito.set_volume(0.8)
sonido_fuego = pygame.mixer.Sound('Machine Learning/SARSA/sonido_fuego.mp3')
sonido_fuego.set_volume(0.6)

MAX_PASOS = 200

dimensiones = (4,8)
estado_inicial = (3,0)
estado_objetivo = (3,7)
trampas = [(0,2),(0,7),(1,5),(2,1),(1,3),(2,5)]
for x in range(1,7):
    trampas.append((3,x))
acciones = [(0,-1),(0,1),(-1,0),(1,0)] #arriba abajo izquierda derecha
acciones_simbolos = ['←','→','↑','↓']
num_estados = dimensiones[0] * dimensiones[1]
num_acciones = len(acciones)
Q = np.zeros((num_estados,num_acciones))
alpha = 0.2
gamma = 0.99
epsilon = 0.2
episodios = 200



#Clases
class Trampa:
    def __init__(self,posx,posy,ancho,alto):
        self.rect = pygame.Rect(posx,posy,ancho,alto)
    def getrect(self):
        return self.rect


class Personaje:
    def __init__(self,posx,posy,imagen):
        self.posx = posx
        self.posy = posy
        self.imagen = imagen
        self.rect = self.imagen.get_rect()
        self.rect.topleft = (posx,posy)
    def getposx(self):
        return self.posx
    def setposx(self,posx):
        self.posx = posx
    def getposy(self):
        return self.posy
    def setposy(self,posy):
        self.posy = posy
    def setimagen(self,imagen):
        self.imagen = imagen
    def draw(self,screen):
        screen.blit(self.imagen,(self.posy*50,self.posx*50))
    def colision(self,objeto):
        return self.rect.colliderect(objeto.getrect())
    


def estado_a_indice(estado):
    fila,col = estado
    return fila * dimensiones[1] + col
def elegir_accion(estado):
    if random.uniform(0,1) < epsilon:
        return random.randint(0,num_acciones - 1)
    else:
        return np.argmax(Q[estado_a_indice(estado)])
def aplicar_accion(estado,accion_idx):
    accion = acciones[accion_idx]

    nuevo_estado = tuple(np.add(estado,accion))
    recompensa = -1

    if not (0 <= nuevo_estado[0] < dimensiones[0]) or not (0 <= nuevo_estado[1] < dimensiones[1]):
        recompensa = -15
        nuevo_estado = estado
    elif nuevo_estado in trampas:
        recompensa = -15
    elif nuevo_estado == estado_objetivo:
        recompensa = 15
    else:
        recompensa = -1
    terminado = nuevo_estado == estado_objetivo

    return nuevo_estado, recompensa, terminado




def simular_politica(politica,i):
    pygame.init()

    fondo_img = pygame.image.load('Machine Learning/SARSA/finalgrilla.png')
    personaje_img = pygame.image.load('Machine Learning/SARSA/pj.png')
    fuente = pygame.font.SysFont("Arial", 40)
    screen = pygame.display.set_mode((400,250))

    screen = pygame.display.set_mode((400,250))

    #Creacion del personaje
    personaje = Personaje(estado_inicial[0], estado_inicial[1], personaje_img)

    #Creacion de las trampas
    lista_trampas = []
    for (py,px) in trampas:
        lista_trampas.append(Trampa(px*50,py*50,50,50))
    
    terminado = False
    clock = pygame.time.Clock()
    cont_pasos = 0

    while not terminado and cont_pasos <= 20:
        espasmo = False
        for trampa in lista_trampas:
            if personaje.colision(trampa):
                espasmo = True
                break
        if espasmo:
                sonido_fuego.play()
                sonido_grito.play()
                time.sleep(sonido_fuego.get_length())
        else:
            sonido_paso.play()
        
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        
        # Acción según política
        accion = politica[personaje.getposx(), personaje.getposy()]
        df, dc = acciones[accion] #Cuanto me muevo en fila y en columna

        nuevo_estado = (personaje.getposx() + df, personaje.getposy() + dc)
        if not (0 <= nuevo_estado[0] < dimensiones[0]) or not (0 <= nuevo_estado[1] < dimensiones[1]):
            nuevo_estado = (personaje.getposx(), personaje.getposy())
        

        personaje.setposx(nuevo_estado[0])
        personaje.setposy(nuevo_estado[1])
        personaje.rect.topleft = (personaje.getposy()*50, personaje.getposx()*50)
        
        screen.fill((0,0,0))
        screen.blit(fondo_img,(0,0))
        pygame.draw.rect(screen, (0,200,0), (estado_objetivo[1]*50, estado_objetivo[0]*50, 50, 50))

        texto = fuente.render(f"Vuelta: {i} Pasos: {cont_pasos}", True, (255,255,255))  
        screen.blit(texto, (10,200))
        personaje.draw(screen)
        pygame.display.flip()
        clock.tick(7)

        if (personaje.getposx(), personaje.getposy()) == estado_objetivo:
            terminado = True
            time.sleep(5)
            sys.exit()
        
        cont_pasos += 1
    
    pygame.display.quit()
    pygame.quit()

cont = 0


for episodio in range(episodios):
    estado = estado_inicial
    accion_idx = elegir_accion(estado)
    terminado = False
    
    pasos = 0
    while not terminado and pasos <= MAX_PASOS:
        nuevo_estado,recompensa,terminado = aplicar_accion(estado,accion_idx)
        nueva_accion_idx = elegir_accion(nuevo_estado)

        indice = estado_a_indice(estado)
        Q[indice,accion_idx] += alpha * (recompensa + gamma * Q[estado_a_indice(nuevo_estado),nueva_accion_idx] - Q[indice,accion_idx])

        estado, accion_idx = nuevo_estado, nueva_accion_idx
        pasos += 1

        if pasos > MAX_PASOS:
            print(f'Tarda una banda, dejá nomas')

    if episodio % 5 == 0:
        print('Cantidad de pasos: ',pasos)
        politica = np.argmax(Q, axis=1).reshape(dimensiones)
        simular_politica(politica,cont)
    
    cont += 1