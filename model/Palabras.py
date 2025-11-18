from io import *
class Palabras:
    def __init__(self):
        lista_palabras = open("assets/words.txt", "r")
        lista = lista_palabras.read()
        self.palabras = lista.split('\n')
        lista_palabras.close()
    
    def palabra(self):
        for i in range(0, len(self.palabras)):
            yield self.palabras[i]
#Fin de clase