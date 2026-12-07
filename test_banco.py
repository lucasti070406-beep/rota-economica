import tempfile
import unittest
from pathlib import Path
import banco


class TestBanco(unittest.TestCase):
    def setUp(self):
        self.pasta = tempfile.TemporaryDirectory()
        self.original = banco.BANCO
        banco.BANCO = Path(self.pasta.name) / 'teste.db'
        banco.iniciar()

    def tearDown(self):
        banco.BANCO = self.original
        self.pasta.cleanup()

    def test_barato(self):
        dados = banco.consultar('Gasolina mais barata em Fortaleza')
        self.assertEqual(dados['linhas'][0], ('Posto Exemplo B', 'Fortaleza', 'Gasolina', 5.99))

    def test_media(self):
        dados = banco.consultar('Preço médio do etanol em Caucaia')
        self.assertEqual(dados['linhas'], [('Caucaia', 'Etanol', 4.27)])

    def test_comparar(self):
        dados = banco.consultar('Comparar gasolina e etanol em Maracanaú')
        self.assertEqual(len(dados['linhas']), 4)

    def test_cidade_desconhecida(self):
        with self.assertRaises(ValueError):
            banco.consultar('Gasolina em Recife')

    def test_viagem(self):
        self.assertEqual(banco.calcular_viagem(200, 12, 6), {'litros': 16.67, 'total': 100.0})

    def test_viagem_invalida(self):
        with self.assertRaises(ValueError):
            banco.calcular_viagem(100, 0, 6)


if __name__ == '__main__':
    unittest.main()
