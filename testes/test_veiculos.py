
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

        veiculo = Veiculo("Toyota", "Corolla", 2022)

        self.gerenciador.cadastrar(veiculo)

        self.assertIsNotNone(
            self.gerenciador.pesquisar("Corolla")
        )

    def test_remover_veiculo(self):

        veiculo = Veiculo("Honda", "Civic", 2020)

        self.gerenciador.cadastrar(veiculo)

        resultado = self.gerenciador.remover("Civic")

        self.assertTrue(resultado)

        self.assertIsNone(
            self.gerenciador.pesquisar("Civic")
        )


if __name__ == "__main__":
    unittest.main()
