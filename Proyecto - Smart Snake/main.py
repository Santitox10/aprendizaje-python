import pygame,sys


ancho = 400
alto = 400
dimensiones = (400,400)
pantalla = pygame.display.set_mode(dimensiones)

fondo = pygame.image.load('/fondo1.png')

funca = True
while funca:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            funca = False
    pantalla.blit(fondo,(0,0))

    pygame.display.flip()