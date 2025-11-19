from model.Palabras import *

class Ahorcado:
    def __init__(self, jugador):
        self.__jugador=jugador
        self.__p = Palabras()
        self.__objGenerador = self.__p.palabra()
        self.__errores = 0
        self.__nmroaciertos = 0
        self.__aciertos = []
        self.__perdio = True
        self.__estatus = 0
        self.__score = 0

    
    def levelUp(self):
        self.__perdio = True
        self.__errores = 0
        self.__nmroaciertos = 0
        self.__estatus = 0
        del self.__aciertos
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
            self.__aciertos.append(False)


    def evaluar(self, letra_elejida,):
        x=0
        for i in range(0,len(self.__palabra_turno)-1):
            if(letra_elejida == self.__palabra_turno[i]):
                self.__aciertos[i] =True
                x=1

        if (x == 0):
            self.__errores = self.__errores + 1
        else:
            self.__nmroaciertos = self.__nmroaciertos +1
     #   self.EvaluarGanador()
        self.dibujarAhorcado()


    def EvaluarGanador(self):
        x=0
        for i in range(0,len(self.__palabra_turno)-1):
            if self.__aciertos[i] :
                x=x+1
        #si tiene la misma cantidad de aciertos que letras
        print("aciertos x: ",x)
        if(x == len(self.__palabra_turno)-1 ):
            self.__perdio = False
            self.__estatus = 2

    def palabraActual(self):
        return self.__palabra_turno

    def calcularScore(self):
        self.__score = self.__nmroaciertos - self.__errores

    def score(self):
        return self.__score 
    
    def dibujarAhorcado(self):
        match self.__errores:
            case 1:
                print("")
                print("")
                print("")
                print("|    ")
                print("|    ")
                print("|    ")
                print("|     ")
                print("|___________")
            case 2:
                print("")
                print("")
                print("_____")
                print("|    ")
                print("|    ")
                print("|    ")
                print("|     ")
                print("|___________")
            case 3:
                print("")
                print("")
                print("_____")
                print("|    |")
                print("|    ")
                print("|    ")
                print("|     ")
                print("|___________")
            case 4:
                print("")
                print("")
                print("_____")
                print("|    |")
                print("|    0")
                print("|    ")
                print("|     ")
                print("|___________")
            case 5:
                print("")
                print("")
                print("_____")
                print("|    |")
                print("|    0")
                print("|   / ")
                print("|     ")
                print("|___________")
            case 6:
                print("")
                print("")
                print("_____")
                print("|    |")
                print("|    0")
                print("|   /| ")
                print("|     ")
                print("|___________")
            case 7:
                print("")
                print("")
                print("_____")
                print("|    |")
                print("|    0")
                print("|   /|\ ")
                print("|     ")
                print("|___________")
            case 8:
                print("")
                print("")
                print("_____")
                print("|    |")
                print("|    0")
                print("|   /|\ ")
                print("|    / ")
                print("|___________")
            case 9:
                print("")
                print("")
                print("_____")
                print("|    |")
                print("|    0")
                print("|   /|\ ")
                print("|    /\ ")
                print("|___________")
                self.__perdio = False
                self.__estatus = 1

    def getEstatus(self):
        return self.__estatus

    def getPerdio(self):
        return self.__perdio
        
    __jugador=""
