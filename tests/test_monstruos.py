import contextlib
import io
import unittest
from unittest.mock import patch

from main import (Monstruo, Gato, Payaso, Zombies, Leviatan, Guerrero,
                  Mago, generarMonstruo, iniciarcombate)


class MonstruosTest(unittest.TestCase):
    def setUp(self):
        self.salida = contextlib.redirect_stdout(io.StringIO())
        self.salida.__enter__()
        self.addCleanup(self.salida.__exit__, None, None, None)

    def test_base_abstracta(self):
        with self.assertRaises(TypeError):
            Monstruo('Prueba', 10, 1, 0, 0, 0)

    def test_privacidad_y_limites(self):
        for clase in (Gato, Payaso, Zombies, Leviatan):
            for nivel in (1, 2, 3):
                enemigo = clase(nivel)
                self.assertTrue(all(k.startswith('_Monstruo__') for k in vars(enemigo)))
                enemigo.vida = -100
                self.assertEqual(enemigo.vida, 0)
                enemigo.vida = 10000
                self.assertEqual(enemigo.vida, enemigo.vida_max)
                for atributo in ('nombre', 'ataque', 'defensa', 'oro', 'exp'):
                    with self.assertRaises(AttributeError):
                        setattr(enemigo, atributo, None)

    def test_fronteras_probabilidad(self):
        for azar, clase in ((1,Gato),(35,Gato),(36,Payaso),(70,Payaso),
                            (71,Zombies),(95,Zombies),(96,Leviatan),(100,Leviatan)):
            with patch('main.random.randint', return_value=azar):
                self.assertIsInstance(generarMonstruo(2), clase)

    def test_especiales_y_danio(self):
        for clase, multiplicador in ((Gato,2),(Payaso,4),(Zombies,3),(Leviatan,2)):
            enemigo = clase(1)
            heroe = Guerrero('Prueba')
            vida = heroe.vida
            enemigo.habilidad_especial(heroe)
            esperado = max(1, enemigo.ataque * multiplicador - heroe.defensa)
            self.assertEqual(heroe.vida, max(0, vida-esperado))

    def test_danio_real_es_consistente_y_sin_mensaje_duplicado(self):
        for especial in (False, True):
            heroe = Guerrero('Prueba')
            heroe.vida = 1
            salida = io.StringIO()
            with patch('builtins.input', return_value='1'), patch('main.random.randint', return_value=1 if especial else 100):
                with contextlib.redirect_stdout(salida):
                    resultado = iniciarcombate(heroe, Payaso(1))
            self.assertEqual(resultado, ('derrota','Payaso',1))
            self.assertEqual(salida.getvalue().count('Tu HP actual:'),1)

    def test_victoria_y_recompensas(self):
        heroe = Mago('Prueba')
        enemigo = Gato(1)
        enemigo.vida = 1
        oro = heroe.oro
        with patch('builtins.input', return_value='1'), patch('main.random.randint',return_value=100):
            resultado = iniciarcombate(heroe, enemigo)
        self.assertEqual(resultado[0], 'victoria')
        self.assertEqual(heroe.oro, oro+enemigo.oro)
        self.assertEqual(heroe.exp, enemigo.exp)

    def test_estadisticas_por_nivel(self):
        bases = ((Gato, 15, 7, 15, 5, 50), (Payaso, 20, 25, 20, 80, 10),
                 (Zombies, 30, 15, 5, 20, 15), (Leviatan, 100, 50, 10, 100, 50))
        for clase, vida, ataque, defensa, oro, exp in bases:
            for nivel in (1, 2, 3):
                enemigo = clase(nivel)
                self.assertEqual(enemigo.vida, vida + nivel * 10)
                self.assertEqual(enemigo.ataque, ataque + nivel * 3)
                self.assertEqual((enemigo.defensa, enemigo.oro, enemigo.exp),
                                 (defensa + int(nivel * 1.5), oro + int(nivel * 1.5),
                                  exp + int(nivel * 1.5)))
