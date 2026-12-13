
class Conta:

    def __init__(self, numero, titular, saldo=0):
        self.numero = str(numero)
        self.titular = titular
        self.saldo = float(saldo)

    def apresentar(self):
        return (
            f"Conta: {self.numero}\n"
            f"Titular: {self.titular}\n"
            f"Saldo: R$ {self.saldo:.2f}"
        )
