from random import choice

class Personagem():
    def __init__(self, nome, classe, poder, vida):
        self.nome = nome
        self.classe = classe
        self.poder = poder
        self.vida = max(0, vida)
        self.habilidades = {}

    def __str__(self):
        return f"Nome: {self.nome}\nClasse: {self.classe}\nQuantidade de poder: {self.poder}\nQuantidade de vida: {self.vida:.0f}\n"

    def receber_dano(self, dano):
        self.vida = max(0, self.vida - dano)
        return self.vida

    def treinar(self, treino):
        self.poder += treino
        return self.poder

    def atacar(self, alvo):
        ataque, dano = choice(list((self.habilidades.items())))
        return f"{alvo.nome} recebeu um(a) {ataque} e sofreu {dano * self.poder:.0f} de dano, ficou com {alvo.receber_dano(dano * self.poder):.0f} de vida"

    def adicionar_poder(self, nome_poder, porcentagem):
        if porcentagem <= 0 or porcentagem >= 1:
            return "Impossivel adicionar essa habilidade\n"
        else:
            if nome_poder in self.habilidades:
                print("Habilidade já existente, porcentagem mudada\n")
            else:
                print("Habilidade adicionada\n")
        self.habilidades[nome_poder] = porcentagem

class Guerreiro(Personagem):

    def __init__(self, nome, classe, poder, vida):
        super().__init__(nome, classe, poder, vida)
        self.habilidades.update({"Espadada": 0.5, "Soco": 0.2, "Chute": 0.1}) # - > porcentagem

class Mago(Personagem):

    def __init__(self, nome, classe, poder, vida, mana):
        super().__init__(nome, classe, poder, vida)
        self.mana = mana
        self.habilidades.update({"Feitiço de Fogo": {"Dano": 0.5, "Mana": 50},
                                "Feitiço de Levitação": {"Dano": 0.2, "Mana": 20},
                                "Feitiço de Choque": {"Dano": 0.15, "Mana":  15}
                                }) # - > porcentagem

    def atacar(self, alvo):
        ataque, dano = choice(list((self.habilidades.items())))
        if self.mana < dano["Mana"]:
            print(f"Imporssivel realizar o {ataque}\n")
            return
        else:
            self.mana -= dano["Mana"]
            print(f"{alvo.nome} recebeu um(a) {ataque} e sofreu {dano["Dano"] * self.poder:.0f} de dano, ficou com {alvo.receber_dano(dano["Dano"] * self.poder):.0f} de vida\n")
