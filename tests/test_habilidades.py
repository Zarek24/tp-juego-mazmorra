from soporte_monstruos import MonstruoPrueba
import contextlib
import io
import unittest
from unittest.mock import patch

from main import Heroe, Guerrero, Picaro, Mago, iniciarcombate


class HabilidadesTest(unittest.TestCase):
    def setUp(self):
        salida = contextlib.redirect_stdout(io.StringIO())
        salida.__enter__()
        self.addCleanup(salida.__exit__, None, None, None)

    def test_heroe_es_abstracto(self):
        with self.assertRaises(TypeError):
            Heroe('A', 'Heroe', 100, 10, 5, 0, 1, 0)

        class Incompleto(Heroe):
            pass

        with self.assertRaises(TypeError):
            Incompleto('A', 'Heroe', 100, 10, 5, 0, 1, 0)

    def test_cada_habilidad_aplica_su_formula(self):
        for clase, esperado in ((Guerrero, 20), (Picaro, 5), (Mago, 25)):
            with self.subTest(clase=clase.__name__):
                enemigo = MonstruoPrueba(nombre='Prueba', hp=100, defensa=10)
                heroe = clase('A')
                self.assertEqual(heroe.habilidad_especial(enemigo), esperado)
                self.assertEqual(enemigo.vida, 100 - esperado)
                if clase is Mago:
                    self.assertEqual(heroe.mana, 60)

    def test_magia_insuficiente_no_modifica_enemigo(self):
        mago = Mago('A')
        mago.mana = 39
        enemigo = MonstruoPrueba(nombre='Prueba', hp=100, defensa=10)
        self.assertEqual(mago.habilidad_especial(enemigo), 0)
        self.assertEqual(enemigo.vida, 100)
        self.assertEqual(mago.mana, 39)

    def test_combate_despacha_habilidad_en_todas_las_clases(self):
        for clase in (Guerrero, Picaro, Mago):
            with self.subTest(clase=clase.__name__):
                heroe = clase('A')
                enemigo = MonstruoPrueba(**{'nombre': 'Prueba', 'hp': 5, 'defensa': 0,
                           'ataque': 10, 'oro': 1, 'exp': 1})
                with patch.object(heroe, 'habilidad_especial', wraps=heroe.habilidad_especial) as habilidad:
                    with patch('builtins.input', return_value='2'), patch('main.random.randint', return_value=100):
                        self.assertEqual(iniciarcombate(heroe, enemigo)[0], 'victoria')
                    habilidad.assert_called_once_with(enemigo)

    def test_ataque_critico_sigue_funcionando(self):
        picaro = Picaro('A')
        enemigo = MonstruoPrueba(**{'nombre': 'Prueba', 'hp': 100, 'defensa': 0})
        with patch('main.random.randint', return_value=1):
            self.assertEqual(picaro.atacar(enemigo), 20)
        self.assertEqual(enemigo.vida, 80)

