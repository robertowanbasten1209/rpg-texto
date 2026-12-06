class Personagem():
    def __init__(self, nome, classe, poder, vida):
        self.nome = nome
        self.classe = classe
        self.poder = poder
        self.vida = vida

    def receber_dano(self, dano):
        self.vida -= dano
        return self.vida

    def treinar(self, treino):
        self.poder += treino
        return self.poder

    def atacar(self, alvo):
        alvo.receber_dano(self.poder)

mago = Personagem("Alfredo", "Mago", 12_000, 3_000)
print(mago.receber_dano(4000))

guerreiro = Personagem("Daniel", "Guerreiro", 30_000, 6_000)
guerreiro.atacar(mago)

