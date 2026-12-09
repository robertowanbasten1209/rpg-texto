from random import choice

class Personagem():
    def __init__(self, nome, classe, poder, vida):
        self.nome = nome
        self.classe = classe
        self.poder = poder
        self.vida = vida

    def __str__(self):
        return f"Nome: {self.nome}\nClasse: {self.classe}\nQuantidade de poder: {self.poder}\nQuantidade de vida: {self.vida}\n"

    def receber_dano(self, dano):
        self.vida = max(0, self.vida - dano)
        return self.vida

    def treinar(self, treino):
        self.poder += treino
        return self.poder

    def atacar(self, alvo):
        ataque, dano = choice(list((self.poderes.items())))
        return f"{alvo.nome} recebeu um(a) {ataque} e sofreu {dano * self.poder:.0f} de dano, ficou com {alvo.receber_dano(dano * self.poder):.0f}"

class Guerreiro(Personagem):

    def __init__(self, nome, classe, poder, vida):
        super().__init__(nome, classe, poder, vida)
        self.poderes = {"Espadada": 0.5, "Soco": 0.2, "Chute": 0.1} # - > porcentagem

class Mago(Personagem):

    def __init__(self, nome, classe, poder, vida):
        super().__init__(nome, classe, poder, vida)
        self.poderes = {"Feitiço de Fogo": 0.5, "Feitiço de Levitação": 0.2, "Feitiço de Choque": 0.15} # - > porcentagem
