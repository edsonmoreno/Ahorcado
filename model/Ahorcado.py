from model.Palabras import *

class Ahorcado:
    def __init__(self, jugador):
        self.__jugador=jugador
        self.__p = Palabras()
        self.__objGenerador = self.__p.palabra()

    def juego(self):
        print(" ",end=" ")
        for i in range(0,len(self.__palabra_turno)):
            print("_",end=" ")

    def cargarPalabra(self):    
        self.__palabra_turno = next(self.__objGenerador)
        self.__tampalabra = len(self.__palabra_turno)
       # self.juego()
        #print("")

    __jugador=""
