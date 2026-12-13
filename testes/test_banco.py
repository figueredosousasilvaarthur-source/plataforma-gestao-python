
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from banco.banco import Banco
from banco_de_dados.conexao import criar_tabelas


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
        self.banco = Banco()

    def tearDown(self):
        self.patch_banco.stop()
        self.pasta.cleanup()

    def test_criar_conta(self):
        conta = self.banco.criar_conta("Maria")
        self.assertEqual(conta.numero, "0001")
        self.assertEqual(conta.titular, "Maria")

    def test_depositar(self):
        conta = self.banco.criar_conta("João")
        self.assertTrue(self.banco.depositar(conta.numero, 500))
        atualizada = self.banco.buscar_conta(conta.numero)
        self.assertEqual(atualizada.saldo, 500)

    def test_sacar(self):
        conta = self.banco.criar_conta("Pedro")
        self.banco.depositar(conta.numero, 500)
        self.assertTrue(self.banco.sacar(conta.numero, 200))
        atualizada = self.banco.buscar_conta(conta.numero)
        self.assertEqual(atualizada.saldo, 300)

    def test_nao_permitir_saque_sem_saldo(self):
        conta = self.banco.criar_conta("Ana")
        self.assertFalse(self.banco.sacar(conta.numero, 100))

    def test_nao_depositar_valor_negativo(self):
        conta = self.banco.criar_conta("Carlos")
        with self.assertRaises(ValueError):
            self.banco.depositar(conta.numero, -10)


if __name__ == "__main__":
    unittest.main()
