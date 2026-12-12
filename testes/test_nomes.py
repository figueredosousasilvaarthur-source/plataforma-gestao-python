
import unittest

from nomes.gerador import GeradorNomes


class TesteNomes(unittest.TestCase):

    def setUp(self):
        self.gerador = GeradorNomes()

    def test_gerar_nome(self):

        nome = self.gerador.gerar()

        self.assertEqual(len(nome.split()), 2)

    def test_adicionar_nome(self):

        resultado = self.gerador.adicionar_nome("Mariana")

        self.assertTrue(resultado)

    def test_impedir_nome_duplicado(self):

        self.gerador.adicionar_nome("Mariana")

        resultado = self.gerador.adicionar_nome("Mariana")

        self.assertFalse(resultado)


if __name__ == "__main__":
    unittest.main()
