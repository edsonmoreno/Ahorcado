import sqlite3
class Jugador :
    def __init__(self, nombre):
        self.__nombre = nombre
        self.__score_actual = 0
        self.__score = 0
        self.__level = 0

    def regstrarAvance(self, score, level):
        self.__score = score
        self.__level = level    

    def salvar(self):
        memoria = sqlite3.connect("assets/record.db")
        puntero = memoria.cursor()
        sentencia = ''' CREATE TABLE IF NOT EXISTS 
        jugador(id INTEGER PRIMARY KEY,
                nombre VARCHAR(20),
                score INTEGER,
                level INTEGER )
        '''
        puntero.execute(sentencia)
        memoria.commit()
        puntero.execute("INSERT INTO jugador(nombre, score, level) VALUES(?,?,?)",(self.__nombre, self.__score, self.__level))
        memoria.commit()
        memoria.close()
    #fin metodo salvar