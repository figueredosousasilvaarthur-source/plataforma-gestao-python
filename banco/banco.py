
from banco.conta import Conta
from banco_de_dados.conexao import conectar


class Banco:

    def __init__(self, nome):
        self.nome = nome

    def criar_conta(self, titular):

        titular = titular.strip()

        if not titular:
            print("Nome inválido!")
            return None

        conexao = conectar()

        try:
            registro = conexao.execute(
                """
                SELECT numero
                FROM contas
                ORDER BY CAST(numero AS INTEGER) DESC
                LIMIT 1
                """
            ).fetchone()

            if registro:
                proximo_numero = int(registro["numero"]) + 1
            else:
                proximo_numero = 1

            numero = str(proximo_numero).zfill(4)

            conexao.execute(
                """
                INSERT INTO contas (numero, titular)
                VALUES (?, ?)
                """,
                (numero, titular)
            )

            conexao.commit()

            print("\nConta criada!")
            print(f"Número: {numero}")
            print(f"Titular: {titular}")

            return Conta(titular, numero)

        finally:
            conexao.close()

    def buscar_conta(self, numero):

        conexao = conectar()

        try:
            registro = conexao.execute(
                """
                SELECT numero, titular
                FROM contas
                WHERE numero = ?
                """,
                (numero,)
            ).fetchone()

        finally:
            conexao.close()

        if registro is None:
            print("Conta não encontrada.")
            return None

        return Conta(
            registro["titular"],
            registro["numero"]
        )

    def listar_contas(self):

        conexao = conectar()

        try:
            contas = conexao.execute(
                """
                SELECT numero, titular, saldo
                FROM contas
                ORDER BY numero
                """
            ).fetchall()

        finally:
            conexao.close()

        if not contas:
            print("Nenhuma conta cadastrada.")
            return

        print("\n=== CONTAS CADASTRADAS ===")

        for conta in contas:
            print(
                f"Conta: {conta['numero']} | "
                f"Titular: {conta['titular']} | "
                f"Saldo: R$ {conta['saldo']:.2f}"
            )
