from model.Jugador import *
class JugadorController():
    def __init__(self, nombre):
        self.__jugador = Jugador(nombre)
    
    def salvar(self):
        self.__jugador.salvar()
    
    def UPDATE(self, score, level):
        self.__jugador.regstrarAvance(score, level)
