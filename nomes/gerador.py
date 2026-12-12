import random


class GeradorNomes:

    def __init__(self):
        self.nomes = [
            "Arthur",
            "Lucas",
            "Pedro",
            "Gabriel"
        ]

        self.sobrenomes = [
            "Silva",
            "Santos",
            "Oliveira",
            "Souza"
        ]

    def gerar(self):
        nome = random.choice(self.nomes)
        sobrenome = random.choice(self.sobrenomes)

        return f"{nome} {sobrenome}"

    def gerar_varios(self, quantidade):
        return [
            self.gerar()
            for _ in range(quantidade)
        ]

    def adicionar_nome(self, nome):

        if nome and nome not in self.nomes:
            self.nomes.append(nome)
            return True

        return False

    def adicionar_sobrenome(self, sobrenome):

        if sobrenome and sobrenome not in self.sobrenomes:
            self.sobrenomes.append(sobrenome)
            return True

        return False