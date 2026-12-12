
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from banco_de_dados.conexao import criar_tabelas
from banco.banco import Banco


class TesteBanco(unittest.TestCase):

    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()

        self.caminho = Path(self.pasta.name) / "teste.db"

        criar_tabelas(self.caminho)

        self.patch_banco = patch(
            "banco_de_dados.conexao.CAMINHO_BANCO",
            self.caminho
        )

        self.patch_banco.start()

        self.banco = Banco("Banco de Testes")

    def tearDown(self):
        self.patch_banco.stop()
        self.pasta.cleanup()

    def test_criar_conta(self):

        conta = self.banco.criar_conta("Maria")

        self.assertIsNotNone(conta)
        self.assertEqual(conta.titular, "Maria")

    def test_depositar(self):

        conta = self.banco.criar_conta("João")

        resultado = conta.depositar(100)

        self.assertTrue(resultado)
        self.assertEqual(conta.saldo, 100)

    def test_sacar(self):

        conta = self.banco.criar_conta("Pedro")

        conta.depositar(100)

        resultado = conta.sacar(30)

        self.assertTrue(resultado)
        self.assertEqual(conta.saldo, 70)

    def test_nao_permitir_saque_sem_saldo(self):

        conta = self.banco.criar_conta("Ana")

        resultado = conta.sacar(50)

        self.assertFalse(resultado)
        self.assertEqual(conta.saldo, 0)


if __name__ == "__main__":
    unittest.main()
