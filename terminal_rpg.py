class Personagem():
    def __init__(self, nome, classe, poder, vida):
        self.nome = nome
        self.classe = classe
        self.poder = poder
        self.vida = vida

    def __str__(self):
        return f" Nome: {self.nome}\n Classe: {self.classe}\n Quantidade de poder inicial: {self.poder}\n Quantidade de vida incial: {self.vida}"

    def receber_dano(self, dano):
        self.vida -= dano
        vida = max(0, self.vida)
        return vida

    def treinar(self, treino):
        self.poder += treino
        return self.poder

    def atacar(self, alvo):
        return alvo.receber_dano(self.poder)


