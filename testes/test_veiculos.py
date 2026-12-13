
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from banco_de_dados.conexao import criar_tabelas
from veiculos.veiculo import Veiculo, GerenciadorVeiculos


class TesteVeiculos(unittest.TestCase):

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.caminho = Path(self.pasta.name) / "teste.db"
        criar_tabelas(self.caminho)

        self.patch_banco = patch(
            "banco_de_dados.conexao.CAMINHO_BANCO",
            self.caminho
        )
        self.patch_banco.start()
        self.gerenciador = GerenciadorVeiculos()

    def tearDown(self):
        self.patch_banco.stop()
        self.pasta.cleanup()

    def test_cadastrar_veiculo(self):
        veiculo = self.gerenciador.cadastrar(
            Veiculo("Toyota", "Corolla", 2022)
        )
        self.assertIsNotNone(veiculo.id)
        self.assertIsNotNone(self.gerenciador.pesquisar("Corolla"))

    def test_remover_veiculo(self):
        veiculo = self.gerenciador.cadastrar(
            Veiculo("Honda", "Civic", 2020)
        )
        self.assertTrue(self.gerenciador.remover_por_id(veiculo.id))
        self.assertIsNone(self.gerenciador.pesquisar("Civic"))

    def test_atualizar_veiculo_por_id(self):
        veiculo = self.gerenciador.cadastrar(
            Veiculo("Toyota", "Corolla", 2022)
        )

        resultado = self.gerenciador.atualizar_por_id(
            veiculo.id, "Honda", "Civic", 2025
        )

        atualizado = self.gerenciador.pesquisar("Civic")

        self.assertTrue(resultado)
        self.assertEqual(atualizado.marca, "Honda")
        self.assertEqual(atualizado.ano, 2025)

    def test_rejeitar_ano_invalido(self):
        with self.assertRaises(ValueError):
            self.gerenciador.cadastrar(
                Veiculo("Marca", "Modelo", 1800)
            )


if __name__ == "__main__":
    unittest.main()
