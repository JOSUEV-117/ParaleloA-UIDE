import pygame 
import random
import sys
"""Importacion de las librerias a utilizar"""

pygame.init()

ANCHO, ALTO = 800, 600
VENTANA=pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Atari Pong")
BLANCO=(255, 255, 255)
NEGRO=(0, 0, 0)
GRIS=(100, 100, 100)
FUENTE=pygame.font.SysFont("Arial", 36)
FUENTE_TITULO=pygame.font.SysFont("Arial", 60)
"""Establecimiento de las variables a utilizar, como colores, fuentes, entre otros"""

def texto_centrado(texto, y, font=FUENTE):
    render=font.render(texto, True, BLANCO)
    VENTANA.blit(render,(ANCHO//2-render.get_width()//2,y))
"""Creacion de la pantalla incial"""

def boton(x, y, w, h, texto):
    mouse=pygame.mouse.get_pos()
    click=pygame.mouse.get_pressed()

    if x<mouse[0]<x+w and y<mouse[1]<y+h:
        color=BLANCO
        if click[0]==1:
            return True
    else:
        color=GRIS

    pygame.draw.rect(VENTANA, color, (x, y, w, h))
    render=FUENTE.render(texto, True, NEGRO)
    VENTANA.blit(render, (x + w/2-render.get_width()/2, y + 10))

    return False
"""Creacion de las funciones sobre el funcionamiento del mouse en la pantalla principal del juego"""

def menu_principal():
    while True:
        VENTANA.fill(NEGRO)
        texto_centrado("Atari Pong", 100, FUENTE_TITULO)
        iniciar=boton(ANCHO//2-150, 300, 300, 60, "INICIAR")
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

        if iniciar:
            return
"""Creacion de la funcion de pantalla principal"""

def menu_si_no(pregunta):
    seleccion = None
    while seleccion is None:
        VENTANA.fill(NEGRO)
        texto_centrado(pregunta, 200)
        texto_centrado("Presiona S para SI", 300)
        texto_centrado("Presiona N para NO", 350)
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_s:
                    seleccion=True
                elif e.key==pygame.K_n:
                    seleccion=False
    return seleccion
"""Creacion de la funcion del menu de controles"""

def mostrar_controles():
    mostrando = True
    while mostrando:
        VENTANA.fill(NEGRO)
        texto_centrado("CONTROLES:", 100)
        texto_centrado("W - Subir", 200)
        texto_centrado("S - Bajar", 250)
        texto_centrado("ENTER para regresar", 400)
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type==pygame.KEYDOWN and e.key==pygame.K_RETURN:
                mostrando=False
"""Creacion del menu donde para el apartado de los controles"""


def seleccionar_puntaje():
    opciones=[10, 20, 30]
    indice=0

    while True:
        VENTANA.fill(NEGRO)
        texto_centrado("Selecciona el puntaje objetivo:", 150)
        texto_centrado(f"{opciones[indice]} PUNTOS", 250)
        texto_centrado("← → para cambiar | ENTER para elegir", 350)
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type==pygame.KEYDOWN:
                if e.key==pygame.K_RIGHT:
                    indice=(indice+1)%len(opciones)
                elif e.key==pygame.K_LEFT:
                    indice=(indice-1)%len(opciones)
                elif e.key==pygame.K_RETURN:
                    return opciones[indice]
"""Creacion del menu para la seleccion del puntaje"""



"""Creacion del Bucle principal del juego"""

def juego(puntaje_objetivo):

    pala_jugador=pygame.Rect(20, ALTO//2-60, 15, 120)
    pala_cpu=pygame.Rect(ANCHO-35, ALTO//2-60, 15, 120)
    pelota=pygame.Rect(ANCHO//2-10, ALTO//2-10, 20, 20)

    vel_x=random.choice([-5, 5]) #Velocidad de la pelota
    vel_y=random.choice([-5, 5])

    puntos_jugador=0 #Puntaje inicial
    puntos_cpu=0

    clock=pygame.time.Clock() #Control de fotogramas/fluidez del juego

    while True:
        clock.tick(60) 

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
                sys.exit()

        teclas=pygame.key.get_pressed() #Controles del jugador
        if teclas[pygame.K_w] and pala_jugador.top>0:
            pala_jugador.y-=6
        if teclas[pygame.K_s] and pala_jugador.bottom<ALTO:
            pala_jugador.y+=6

        if pala_cpu.centery<pelota.centery: #Movimiento de la pala de la computadora
            pala_cpu.y+=6
        if pala_cpu.centery>pelota.centery:
            pala_cpu.y-=6

        pelota.x+=vel_x #Movimiento de la pelota
        pelota.y+=vel_y

        if pelota.top<=0 or pelota.bottom >= ALTO: #nversion del movimiento arriba y abajo
            vel_y *=-1

        if pelota.colliderect(pala_jugador) or pelota.colliderect(pala_cpu): #Inversion del movimiento derecha a izquierda
            vel_x *=-1

        if pelota.left<=0:
            puntos_cpu+=1
            pelota.center=(ANCHO//2, ALTO//2)
            vel_x=random.choice([-5, 5])

        if pelota.right>=ANCHO: 
            puntos_jugador+=1
            pelota.center=(ANCHO//2, ALTO//2)
            vel_x=random.choice([-5, 5])

        if puntos_jugador>=puntaje_objetivo or puntos_cpu>=puntaje_objetivo:
            return puntos_jugador, puntos_cpu



        VENTANA.fill(NEGRO)
        pygame.draw.rect(VENTANA, BLANCO, pala_jugador)
        pygame.draw.rect(VENTANA, BLANCO, pala_cpu)
        pygame.draw.ellipse(VENTANA, BLANCO, pelota)
        pygame.draw.aaline(VENTANA, BLANCO, (ANCHO//2, 0), (ANCHO//2, ALTO))
        marcador = FUENTE.render(f"{puntos_jugador} - {puntos_cpu}", True, BLANCO)
        VENTANA.blit(marcador, (ANCHO//2 - marcador.get_width()//2, 20))
        pygame.display.flip()
"""Creacion del fondo del juego"""

def pantalla_final(jugador, cpu):
    while True:
        VENTANA.fill(NEGRO)
        if jugador > cpu:
            texto_centrado("¡GANASTE!", 200)
        else:
            texto_centrado("GAME OVER", 200)
        texto_centrado("ENTER para regresar al menú", 350)
        pygame.display.flip()

        for e in pygame.event.get():
            if e.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type==pygame.KEYDOWN and e.key==pygame.K_RETURN:
                return
"""Creacion de la pantalla final del juego"""

"""Creacion del menu principal"""
def main():
    while True:
        menu_principal() #Menu principal
        while True:
            aprender=menu_si_no("¿Quieres aprender los controles?") #Controles
            if aprender:
                mostrar_controles()
            else:
                break

        puntaje_objetivo=seleccionar_puntaje() #Seleccion del puntaje

        pj, pc=juego(puntaje_objetivo) #Inicio

        pantalla_final(pj, pc) #Game over

main()