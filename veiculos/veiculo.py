
from dataclasses import dataclass
from banco_de_dados.conexao import conectar


@dataclass
class Veiculo:
    marca: str
    modelo: str
    ano: int
    id: int = None

    def apresentar(self):
        return f"{self.marca} {self.modelo} - {self.ano}"


class GerenciadorVeiculos:

    def cadastrar(self, veiculo):
        if not veiculo.marca or not veiculo.marca.strip():
            raise ValueError("A marca é obrigatória.")

        if not veiculo.modelo or not veiculo.modelo.strip():
            raise ValueError("O modelo é obrigatório.")

        if not isinstance(veiculo.ano, int) or veiculo.ano < 1886:
            raise ValueError("Ano inválido.")

        conexao = conectar()

        try:
            cursor = conexao.execute(
                """
                INSERT INTO veiculos (marca, modelo, ano)
                VALUES (?, ?, ?)
                """,
                (veiculo.marca.strip(), veiculo.modelo.strip(), veiculo.ano)
            )

            conexao.commit()
            veiculo.id = cursor.lastrowid
            return veiculo

        finally:
            conexao.close()

    def listar(self, retornar=False):
        conexao = conectar()

        try:
            registros = conexao.execute(
                "SELECT id, marca, modelo, ano FROM veiculos ORDER BY id"
            ).fetchall()

        finally:
            conexao.close()

        veiculos = [
            Veiculo(r["marca"], r["modelo"], r["ano"], r["id"])
            for r in registros
        ]

        if not retornar:
            if not veiculos:
                print("Nenhum veículo cadastrado.")
            else:
                for veiculo in veiculos:
                    print(f"ID {veiculo.id}: {veiculo.apresentar()}")

        return veiculos

    def pesquisar(self, modelo):
        conexao = conectar()

        try:
            registro = conexao.execute(
                """
                SELECT id, marca, modelo, ano
                FROM veiculos
                WHERE modelo = ? COLLATE NOCASE
                ORDER BY id
                LIMIT 1
                """,
                (modelo.strip(),)
            ).fetchone()

        finally:
            conexao.close()

        if registro is None:
            return None

        return Veiculo(
            registro["marca"],
            registro["modelo"],
            registro["ano"],
            registro["id"]
        )

    def atualizar_por_id(self, veiculo_id, marca, modelo, ano):
        if not marca or not marca.strip():
            raise ValueError("A marca é obrigatória.")

        if not modelo or not modelo.strip():
            raise ValueError("O modelo é obrigatório.")

        if not isinstance(ano, int) or ano < 1886:
            raise ValueError("Ano inválido.")

        conexao = conectar()

        try:
            cursor = conexao.execute(
                """
                UPDATE veiculos
                SET marca = ?, modelo = ?, ano = ?
                WHERE id = ?
                """,
                (marca.strip(), modelo.strip(), ano, veiculo_id)
            )

            conexao.commit()
            return cursor.rowcount > 0

        finally:
            conexao.close()

    def remover_por_id(self, veiculo_id):
        conexao = conectar()

        try:
            cursor = conexao.execute(
                "DELETE FROM veiculos WHERE id = ?",
                (veiculo_id,)
            )

            conexao.commit()
            return cursor.rowcount > 0

        finally:
            conexao.close()

    def remover(self, modelo):
        veiculo = self.pesquisar(modelo)

        if veiculo is None:
            return False

        return self.remover_por_id(veiculo.id)
