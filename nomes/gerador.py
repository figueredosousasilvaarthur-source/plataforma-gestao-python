
import random


class GeradorNomes:

    def __init__(self):
        self.nomes = []

    def adicionar(self, nome):
        if not nome or not nome.strip():
            raise ValueError("O nome não pode estar vazio.")

        nome = nome.strip()

        if nome.lower() in [n.lower() for n in self.nomes]:
            return False

        self.nomes.append(nome)
        return True

    def gerar(self):
        if not self.nomes:
            return None

        return random.choice(self.nomes)

    def listar(self):
        return self.nomes.copy()
