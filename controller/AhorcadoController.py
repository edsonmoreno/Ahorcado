from model.Ahorcado import *
from view.index import *

class AhorcadoController:
    def __init__(self, jugador):
        self.__jugador = jugador
        self.__level = 0
        self.__vista = Vista(self.__jugador, self.__level)
        

    def play(self):
        a = Ahorcado(self.__jugador)
        a.cargarPalabra()
        while(True):
            letra = self.__vista.mostar(a)
            a.evaluar(letra)
