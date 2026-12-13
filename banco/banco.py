
from banco.conta import Conta
from banco_de_dados.conexao import conectar


class Banco:

    def criar_conta(self, titular):
        if not titular or not titular.strip():
            raise ValueError("O titular é obrigatório.")

        conexao = conectar()

        try:
            ultimo = conexao.execute(
                "SELECT numero FROM contas ORDER BY numero DESC LIMIT 1"
            ).fetchone()

            numero = str(int(ultimo["numero"]) + 1).zfill(4) if ultimo else "0001"

            conexao.execute(
                """
                INSERT INTO contas (numero, titular, saldo)
                VALUES (?, ?, 0)
                """,
                (numero, titular.strip())
            )

            conexao.commit()

            return Conta(numero, titular.strip())

        finally:
            conexao.close()

    def buscar_conta(self, numero):
        conexao = conectar()

        try:
            registro = conexao.execute(
                "SELECT numero, titular, saldo FROM contas WHERE numero = ?",
                (str(numero),)
            ).fetchone()

            if registro is None:
                return None

            return Conta(
                registro["numero"],
                registro["titular"],
                registro["saldo"]
            )

        finally:
            conexao.close()

    def listar_contas(self):
        conexao = conectar()

        try:
            registros = conexao.execute(
                "SELECT numero, titular, saldo FROM contas ORDER BY numero"
            ).fetchall()

            return [
                Conta(r["numero"], r["titular"], r["saldo"])
                for r in registros
            ]

        finally:
            conexao.close()

    def depositar(self, numero, valor):
        if valor <= 0:
            raise ValueError("O depósito deve ser maior que zero.")

        conexao = conectar()

        try:
            cursor = conexao.execute(
                "UPDATE contas SET saldo = saldo + ? WHERE numero = ?",
                (valor, str(numero))
            )

            if cursor.rowcount == 0:
                return False

            conexao.execute(
                """
                INSERT INTO movimentacoes (conta_numero, tipo, valor)
                VALUES (?, 'Depósito', ?)
                """,
                (str(numero), valor)
            )

            conexao.commit()
            return True

        finally:
            conexao.close()

    def sacar(self, numero, valor):
        if valor <= 0:
            raise ValueError("O saque deve ser maior que zero.")

        conexao = conectar()

        try:
            conta = conexao.execute(
                "SELECT saldo FROM contas WHERE numero = ?",
                (str(numero),)
            ).fetchone()

            if conta is None or conta["saldo"] < valor:
                return False

            conexao.execute(
                "UPDATE contas SET saldo = saldo - ? WHERE numero = ?",
                (valor, str(numero))
            )

            conexao.execute(
                """
                INSERT INTO movimentacoes (conta_numero, tipo, valor)
                VALUES (?, 'Saque', ?)
                """,
                (str(numero), valor)
            )

            conexao.commit()
            return True

        finally:
            conexao.close()

    def extrato(self, numero):
        conexao = conectar()

        try:
            return conexao.execute(
                """
                SELECT tipo, valor, data
                FROM movimentacoes
                WHERE conta_numero = ?
                ORDER BY id DESC
                """,
                (str(numero),)
            ).fetchall()

        finally:
            conexao.close()
