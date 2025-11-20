from model.Ahorcado import *
from controller.JugadorController import *
from view.index import *

class AhorcadoController:
    def __init__(self, jugador):
        self.__jugador = jugador
        self.__level = 0
        self.__vista = Vista(self.__jugador, self.__level)
        self.__periste = True
        

    def play(self):
        npc = self.__vista.pantallaBienvenida()
        npj = JugadorController(npc)

        a = Ahorcado(self.__jugador)
        while(self.__periste):
            a.cargarPalabra()
            while(a.getPerdio()):
                letra = self.__vista.mostar(a)
                a.evaluar(letra)
                a.EvaluarGanador()

            if(a.getEstatus() == 2):
                print("!Has ganado!")
                #calcular el puntaje obtenido
                a.calcularScore()
                a.levelUp()
                self.__level = self.__level + 1
            elif(a.getEstatus() == 1):
                print("!Has Perdido!")
                self.__periste = False
            print("La palabra era: ",a.palabraActual())
            npj.UPDATE(a.score(), self.__level)
            input("pulse una tecla para Continuar")
            self.__vista.deseaSalvar(npj)
            self.__vista.nivelUp(self.__level)
            
        
        print("\n\n")

