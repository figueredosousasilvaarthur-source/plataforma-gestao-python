
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from banco_de_dados.conexao import criar_tabelas
from tarefas.gerenciador import Tarefa, GerenciadorTarefas


class TesteTarefas(unittest.TestCase):

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()

        self.caminho = Path(self.pasta.name) / "teste.db"

        criar_tabelas(self.caminho)

        self.patch_banco = patch(
            "banco_de_dados.conexao.CAMINHO_BANCO",
            self.caminho
        )

        self.patch_banco.start()

        self.gerenciador = GerenciadorTarefas()

    def tearDown(self):
        self.patch_banco.stop()
        self.pasta.cleanup()

    def test_adicionar_tarefa(self):

        tarefa = Tarefa(
            "Estudar Python",
            "Aprender SQLite"
        )

        self.gerenciador.adicionar(tarefa)

        tarefas = self.gerenciador.listar(retornar=True)

        self.assertEqual(len(tarefas), 1)

    def test_concluir_tarefa(self):

        tarefa = Tarefa("Estudar programação")

        self.gerenciador.adicionar(tarefa)

        resultado = self.gerenciador.concluir_por_id(tarefa.id)

        self.assertTrue(resultado)

        tarefas = self.gerenciador.listar(retornar=True)

        self.assertTrue(tarefas[0].concluida)

    def test_remover_tarefa(self):

        tarefa = Tarefa("Tarefa temporária")

        self.gerenciador.adicionar(tarefa)

        resultado = self.gerenciador.remover_por_id(tarefa.id)

        self.assertTrue(resultado)

        self.assertEqual(
            self.gerenciador.listar(retornar=True),
            []
        )


if __name__ == "__main__":
    unittest.main()
