
from banco_de_dados.conexao import conectar


class Conta:

    def __init__(self, titular, numero):
        self.titular = titular
        self.numero = numero

    @property
    def saldo(self):
        conexao = conectar()

        try:
            registro = conexao.execute(
                "SELECT saldo FROM contas WHERE numero = ?",
                (self.numero,)
            ).fetchone()

            if registro is None:
                return 0.0

            return float(registro["saldo"])

        finally:
            conexao.close()

    def depositar(self, valor):

        if valor <= 0:
            print("Valor inválido!")
            return False

        conexao = conectar()

        try:
            cursor = conexao.execute(
                """
                UPDATE contas
                SET saldo = saldo + ?
                WHERE numero = ?
                """,
                (valor, self.numero)
            )

            if cursor.rowcount == 0:
                return False

            conexao.execute(
                """
                INSERT INTO movimentacoes
                (conta_numero, tipo, valor)
                VALUES (?, ?, ?)
                """,
                (self.numero, "Depósito", valor)
            )

            conexao.commit()

            print("Depósito realizado!")
            return True

        except Exception:
            conexao.rollback()
            raise

        finally:
            conexao.close()

    def sacar(self, valor):

        if valor <= 0:
            print("Valor inválido!")
            return False

        conexao = conectar()

        try:
            cursor = conexao.execute(
                """
                UPDATE contas
                SET saldo = saldo - ?
                WHERE numero = ? AND saldo >= ?
                """,
                (valor, self.numero, valor)
            )

            if cursor.rowcount == 0:
                print("Saldo insuficiente ou conta inexistente!")
                return False

            conexao.execute(
                """
                INSERT INTO movimentacoes
                (conta_numero, tipo, valor)
                VALUES (?, ?, ?)
                """,
                (self.numero, "Saque", valor)
            )

            conexao.commit()

            print("Saque realizado!")
            return True

        except Exception:
            conexao.rollback()
            raise

        finally:
            conexao.close()

    def consultar_saldo(self):

        print(f"Titular: {self.titular}")
        print(f"Conta: {self.numero}")
        print(f"Saldo: R$ {self.saldo:.2f}")

    def consultar_historico(self):

        conexao = conectar()

        try:
            movimentacoes = conexao.execute(
                """
                SELECT tipo, valor, data
                FROM movimentacoes
                WHERE conta_numero = ?
                ORDER BY id
                """,
                (self.numero,)
            ).fetchall()

        finally:
            conexao.close()

        print("\n=== HISTÓRICO ===")

        if not movimentacoes:
            print("Nenhuma movimentação.")
            return

        for movimentacao in movimentacoes:
            print(
                f"{movimentacao['data']} | "
                f"{movimentacao['tipo']}: "
                f"R$ {movimentacao['valor']:.2f}"
            )
