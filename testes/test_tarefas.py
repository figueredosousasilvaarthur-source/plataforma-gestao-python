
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
        tarefa = self.gerenciador.adicionar(
            Tarefa("Estudar Python", "Aprender SQLite")
        )
        self.assertIsNotNone(tarefa.id)
        self.assertEqual(len(self.gerenciador.listar(retornar=True)), 1)

    def test_concluir_tarefa(self):
        tarefa = self.gerenciador.adicionar(Tarefa("Estudar programação"))
        self.assertTrue(self.gerenciador.concluir_por_id(tarefa.id))

        tarefas = self.gerenciador.listar(retornar=True)
        self.assertTrue(tarefas[0].concluida)

    def test_remover_tarefa(self):
        tarefa = self.gerenciador.adicionar(Tarefa("Tarefa temporária"))
        self.assertTrue(self.gerenciador.remover_por_id(tarefa.id))
        self.assertEqual(self.gerenciador.listar(retornar=True), [])

    def test_editar_tarefa_por_id(self):
        tarefa = self.gerenciador.adicionar(
            Tarefa("Estudar Python", "Estudar o básico")
        )

        resultado = self.gerenciador.editar_por_id(
            tarefa.id,
            "Estudar IA",
            "Aprender inteligência artificial"
        )

        atualizada = self.gerenciador.listar(retornar=True)[0]

        self.assertTrue(resultado)
        self.assertEqual(atualizada.titulo, "Estudar IA")
        self.assertEqual(
            atualizada.descricao,
            "Aprender inteligência artificial"
        )

    def test_listar_tarefas_pendentes(self):
        primeira = self.gerenciador.adicionar(Tarefa("Estudar Python"))
        self.gerenciador.adicionar(Tarefa("Estudar IA"))

        self.gerenciador.concluir_por_id(primeira.id)

        pendentes = self.gerenciador.listar_pendentes(retornar=True)

        self.assertEqual(len(pendentes), 1)
        self.assertEqual(pendentes[0].titulo, "Estudar IA")
        self.assertFalse(pendentes[0].concluida)

    def test_listar_tarefas_concluidas(self):
        tarefa = self.gerenciador.adicionar(Tarefa("Aprender Python"))
        self.gerenciador.concluir_por_id(tarefa.id)

        concluidas = self.gerenciador.listar_concluidas(retornar=True)

        self.assertEqual(len(concluidas), 1)
        self.assertTrue(concluidas[0].concluida)

    def test_rejeitar_titulo_vazio(self):
        with self.assertRaises(ValueError):
            self.gerenciador.adicionar(Tarefa(""))

    def test_editar_tarefa_inexistente(self):
        resultado = self.gerenciador.editar_por_id(
            999, "Novo título", "Descrição"
        )
        self.assertFalse(resultado)


if __name__ == "__main__":
    unittest.main()
