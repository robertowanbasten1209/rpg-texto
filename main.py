from terminal_rpg import *

if __name__ == "__main__":
    
    mago = Mago("Alfredo", "Mago", 12_000, 300)
    guerreiro = Guerreiro("Daniel", "Guerreiro", 2_000, 2_000)

    print(mago)
    print(guerreiro)
    print(guerreiro.adicionar_poder("Espadada Giratória", 0.5))

    print(guerreiro.atacar(mago))
    print(mago)
    print(guerreiro.atacar(mago))
    print(mago)

    