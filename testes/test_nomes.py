
import unittest
from nomes.gerador import GeradorNomes


class TesteNomes(unittest.TestCase):

    def setUp(self):
        self.gerador = GeradorNomes()

    def test_adicionar_nome(self):
        self.assertTrue(self.gerador.adicionar("Maria"))

    def test_gerar_nome(self):
        self.gerador.adicionar("Maria")
        self.assertEqual(self.gerador.gerar(), "Maria")

    def test_impedir_nome_duplicado(self):
        self.gerador.adicionar("Maria")
        self.assertFalse(self.gerador.adicionar("Maria"))

    def test_nao_gerar_sem_nomes(self):
        self.assertIsNone(self.gerador.gerar())


if __name__ == "__main__":
    unittest.main()
