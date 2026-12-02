# Pruebas de las tres versiones. Se ejecutan con: python3 -m unittest -v test_lcs
import random
import unittest

from lcs import lcs_recursiva, lcs_hirschberg, lcs_dinamica, es_subsecuencia, TiempoAgotado


def cadena_aleatoria(n):
    cadena = ""
    for i in range(n):
        cadena = cadena + random.choice("ACGT")
    return cadena


class PruebasLCS(unittest.TestCase):

    # las tres versiones tienen que dar la longitud esperada
    # y lo que devuelven tiene que ser subsecuencia de las dos cadenas
    def comprobar(self, a, b, longitud):
        resultados = [lcs_recursiva(a, b), lcs_hirschberg(a, b), lcs_dinamica(a, b)]
        for r in resultados:
            self.assertEqual(len(r), longitud)
            self.assertTrue(es_subsecuencia(r, a))
            self.assertTrue(es_subsecuencia(r, b))

    def test_ejemplo_clasico(self):
        # ejemplo del libro de Cormen: la LCS tiene longitud 4 (por ejemplo BCBA)
        self.comprobar("ABCBDAB", "BDCABA", 4)

    def test_cadenas_vacias(self):
        self.comprobar("", "", 0)
        self.comprobar("ABC", "", 0)
        self.comprobar("", "ABC", 0)

    def test_sin_nada_en_comun(self):
        self.comprobar("AAAA", "BBBB", 0)

    def test_iguales(self):
        self.comprobar("GATTACA", "GATTACA", 7)

    def test_una_letra(self):
        self.comprobar("A", "CAT", 1)
        self.comprobar("Z", "CAT", 0)

    def test_aleatorias_pequenas(self):
        # comparamos con la dinámica, que es la más fácil de comprobar
        random.seed(1)
        for i in range(200):
            a = cadena_aleatoria(random.randint(0, 9))
            b = cadena_aleatoria(random.randint(0, 9))
            self.comprobar(a, b, len(lcs_dinamica(a, b)))

    def test_hirschberg_grandes(self):
        # con cadenas grandes la recursiva no termina, así que solo B contra C
        random.seed(2)
        for n in [50, 200, 500]:
            a = cadena_aleatoria(n)
            b = cadena_aleatoria(n)
            r = lcs_hirschberg(a, b)
            self.assertEqual(len(r), len(lcs_dinamica(a, b)))
            self.assertTrue(es_subsecuencia(r, a))
            self.assertTrue(es_subsecuencia(r, b))

    def test_limite_de_tiempo(self):
        # con cadenas largas la recursiva tiene que parar por el límite
        a = "ACGT" * 15
        b = "TGCA" * 15
        with self.assertRaises(TiempoAgotado):
            lcs_recursiva(a, b, 0.5)


if __name__ == "__main__":
    unittest.main()
