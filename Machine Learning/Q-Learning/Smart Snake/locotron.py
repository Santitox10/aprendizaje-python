import pygame,sys

dimensiones = (400,400)
pantalla = pygame.display.set_mode(dimensiones)

class Pared:
    def __init__(self,coord_x,coord_y,ancho,alto):
        self.rect = pygame.Rect(coord_x,coord_y,ancho,alto)

class Snake:
    def __init__(self,coord_x,coord_y,vel,imagen):
        self.coord_x = coord_x
        self.coord_y = coord_y
        self.vel = vel
        self.imagen = imagen
        self.rect = self.imagen.get_rect()
        self.rect.topleft = (coord_x,coord_y)
        
    def get_coord_x(self):
        return self.coord_x
    def set_coord_x(self,dx):
        self.coord_x += dx
        self.rect.x += dx
    def get_coord_y(self):
        return self.coord_y
    def set_coord_y(self,dy):
        self.coord_y += dy
        self.rect.y += dy
    def set_image(self,imagen):
        self.imagen = imagen
    def colision(self,pared):
        collide = self.rect.colliderect(pared.rect)
        return collide
    
    def draw(self):
        pantalla.blit(self.imagen,self.rect)

ruta = 'C:/Users/santi/Desktop/Python/Machine Learning/Q-Learning/'
fondo = pygame.image.load(ruta+'fondo1.png')
snake_img = pygame.image.load(ruta+'serpiente1.png')
snake_der = pygame.image.load(ruta+'serpiente_der.png')
snake_izq = pygame.image.load(ruta+'serpiente_izq.png')
posx = 70
posy = 0
snake = Snake(posx,posy,50,snake_img)

p1 = Pared(0,0,50,400)
p2 = Pared(100,0,300,50)
p3 = Pared(350,50,50,250)
p4 = Pared(100,100,300,50)
p5 = Pared(100,200,200,50)
p6 = Pared(100,300,100,250)
p7 = Pared(50,0,50,0)
paredes = [p1,p2,p3,p4,p5,p6,p7] 




funca = True
clock = pygame.time.Clock()
movx = 0
movy = 0
while funca:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            funca = False
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_d:
                movx = snake.vel
                snake.set_image(snake_der)
                snake.set_coord_x(movx)
            if evento.key == pygame.K_a:
                movx = -snake.vel
                snake.set_image(snake_izq)
                snake.set_coord_x(movx) 
            if evento.key == pygame.K_w:
                movy = -snake.vel
                snake.set_coord_y(movy) 
            if evento.key == pygame.K_s:
                snake.set_image(snake_img)
                movy = snake.vel
                snake.set_coord_y(movy)
        
    
    for pared in paredes:
        if snake.colision(pared):
            if movx != 0:
                snake.set_coord_x(-movx)
            elif movy != 0:
                snake.set_coord_y(-movy)

    pantalla.blit(fondo,(0,0))
    snake.draw()



    movx = 0
    movy = 0
    clock.tick(20)
    pygame.display.flip()



