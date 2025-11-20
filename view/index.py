class Vista:
    _niivel = 0
    _jugador = ""
    
    def __init__(self, jugador, nivel):
        self._nivel = nivel
        self._jugador = jugador

    def mostar(self, objahorcado):
        print("--------------------------")
        print("          Ahorcado        ")
        print("--------------------------")
        print(f"             score:{objahorcado.score()}")
        print("")
        print("")
        objahorcado.juego()
        print("\n\n\n")
        print("")
        print("indique una letra...")
        print("Jugador: {} \t niivel:{}".format(self._jugador, self._nivel))
        letra = input("")
        return letra
    
    def pantallaGanador(self):
        pass

    def pantallaBienvenida(self):
        print("Elije un nombre")
        nombre = input()
        self._jugador = nombre
        return nombre
    
    def nivelUp(self, nivel):
        self._nivel = nivel

    def deseaSalvar(self, jugadorController):
        print("¿Desea Salvar su partida?: \ns->si \nn->no")
        resp = input()
        if(resp == "s"):
            jugadorController.salvar()
#fin de clase