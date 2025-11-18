from model.Palabras import *

class Ahorcado:
    def __init__(self, jugador):
        self.__jugador=jugador
        self.__p = Palabras()
        self.__objGenerador = self.__p.palabra()
        self.__errores = 0
        self.__aciertos = []

    def juego(self):
        print(" ",end=" ")
        for i in range(0,len(self.__palabra_turno)-1):
            if(self.__aciertos[i]):
                print(self.__palabra_turno[i],end=" ")
            else :
                print("_",end=" ")

    def cargarPalabra(self):    
        self.__palabra_turno = next(self.__objGenerador)
        self.__tampalabra = len(self.__palabra_turno)
        #llenamos nuestro vector paralelo con informacion de las letras
        #acertadas
        for i in range(0,len(self.__palabra_turno)):
            print("**")
            self.__aciertos.append(False)


    def evaluar(self, letra_elejida,):
        x=0
        for i in range(0,len(self.__palabra_turno)-1):
            if(letra_elejida == self.__palabra_turno[i]):
                self.__aciertos[i] =True
            else:
                print("la letra no esta")
        
    __jugador=""
