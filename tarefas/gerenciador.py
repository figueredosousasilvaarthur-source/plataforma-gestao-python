
from dataclasses import dataclass
from banco_de_dados.conexao import conectar


@dataclass
class Tarefa:
    titulo: str
    descricao: str = ""
    concluida: bool = False
    id: int = None


class GerenciadorTarefas:

    def adicionar(self, tarefa):

        if not tarefa.titulo.strip():
            raise ValueError("O título é obrigatório.")

        conexao = conectar()

        try:
            cursor = conexao.execute(
                """
                INSERT INTO tarefas (titulo, descricao)
                VALUES (?, ?)
                """,
                (
                    tarefa.titulo.strip(),
                    tarefa.descricao.strip()
                )
            )

            conexao.commit()

            tarefa.id = cursor.lastrowid

            return tarefa

        finally:
            conexao.close()

    def listar(self, retornar=False):

        conexao = conectar()

        try:
            registros = conexao.execute(
                """
                SELECT id, titulo, descricao, concluida
                FROM tarefas
                ORDER BY id
                """
            ).fetchall()

        finally:
            conexao.close()

        tarefas = [
            Tarefa(
                registro["titulo"],
                registro["descricao"],
                bool(registro["concluida"]),
                registro["id"]
            )
            for registro in registros
        ]

        if not retornar:

            if not tarefas:
                print("Nenhuma tarefa cadastrada.")
                return []

            for indice, tarefa in enumerate(tarefas, start=1):

                status = (
                    "Concluída"
                    if tarefa.concluida
                    else "Pendente"
                )

                print(
                    f"{indice}. {tarefa.titulo} - {status}"
                )

        return tarefas

    def concluir_por_id(self, tarefa_id):

        conexao = conectar()

        try:
            cursor = conexao.execute(
                """
                UPDATE tarefas
                SET concluida = 1
                WHERE id = ?
                """,
                (tarefa_id,)
            )

            conexao.commit()

            return cursor.rowcount > 0

        finally:
            conexao.close()

    def remover_por_id(self, tarefa_id):

        conexao = conectar()

        try:
            cursor = conexao.execute(
                "DELETE FROM tarefas WHERE id = ?",
                (tarefa_id,)
            )

            conexao.commit()

            return cursor.rowcount > 0

        finally:
            conexao.close()

    def concluir(self, indice):

        tarefas = self.listar(retornar=True)

        if indice < 0 or indice >= len(tarefas):
            return False

        return self.concluir_por_id(tarefas[indice].id)

    def remover(self, indice):

        tarefas = self.listar(retornar=True)

        if indice < 0 or indice >= len(tarefas):
            return False

        return self.remover_por_id(tarefas[indice].id)
