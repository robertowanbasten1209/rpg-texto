from terminal_rpg import *

if __name__ == "__main__":
    
    mago = Mago("Alfredo", "Mago", 12_000, 30_000, 1000)
    guerreiro = Guerreiro("Daniel", "Guerreiro", 20_000, 20_000)

    print(mago)
    print(guerreiro)
    guerreiro.adicionar_poder("Espadada Giratória", 0.5)

    mago.atacar(guerreiro)
    print(guerreiro)
    print(guerreiro.atacar(mago))
    print(mago)
    print(guerreiro.atacar(mago))
    print(mago)

    