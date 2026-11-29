from soporte_monstruos import MonstruoPrueba
import contextlib
import io
import unittest
from unittest.mock import patch

from main import Guerrero, Picaro, Mago, PocionVida, Partida, iniciarcombate, usar_consumible


class FlujosTest(unittest.TestCase):
    def setUp(self):
        self.salida = contextlib.redirect_stdout(io.StringIO())
        self.salida.__enter__()
        self.addCleanup(self.salida.__exit__, None, None, None)

    def enemigo(self, hp=5):
        return MonstruoPrueba(**{'nombre': 'Prueba', 'hp': hp, 'ataque': 11,
                'defensa': 0, 'oro': 10, 'exp': 5})

    def test_ataque_y_recompensas_todas_las_clases(self):
        for clase in (Guerrero, Picaro, Mago):
            with self.subTest(clase=clase.__name__):
                heroe = clase('Aurora')
                oro = heroe.oro
                with patch('builtins.input', return_value='1'), patch('main.random.randint', return_value=100):
                    resultado = iniciarcombate(heroe, self.enemigo())
                self.assertEqual(resultado, ('victoria', 'Prueba', 0))
                self.assertEqual(heroe.oro, oro + 10)
                self.assertEqual(heroe.exp, 5)

    def test_huida_todas_las_clases(self):
        for clase, opcion in ((Guerrero, '4'), (Picaro, '4'), (Mago, '4')):
            with patch('builtins.input', return_value=opcion), patch('main.random.randint', return_value=1):
                self.assertEqual(iniciarcombate(clase('A'), self.enemigo(100))[0], 'huida')

    def test_magia_y_curacion(self):
        mago = Mago('A')
        with patch('builtins.input', return_value='2'), patch('main.random.randint', return_value=100):
            self.assertEqual(iniciarcombate(mago, self.enemigo(25))[0], 'victoria')
        self.assertEqual(mago.mana, 80)  # Gasta 40 y recupera 20 al ganar.
        mago = Mago('A')
        mago.vida = 50
        with patch('builtins.input', side_effect=['5', '4']), patch('main.random.randint', return_value=1):
            iniciarcombate(mago, self.enemigo(100))
        self.assertEqual(mago.vida, 74)  # Cura 30 y recibe 6.
        self.assertEqual(mago.mana, 0)

    def test_pocion_cancelacion_y_consumo(self):
        heroe = Guerrero('A')
        pocion = PocionVida()
        heroe.inventario.append(pocion)
        heroe.vida = 50
        with patch('builtins.input', return_value='2'):
            self.assertFalse(usar_consumible(heroe))
        self.assertEqual(heroe.inventario, [pocion])
        with patch('builtins.input', return_value='1'):
            self.assertTrue(usar_consumible(heroe))
        self.assertEqual(heroe.vida, 100)
        self.assertEqual(heroe.inventario, [])

    def test_cancelar_pocion_no_consume_turno(self):
        heroe = Guerrero('A')
        with patch('builtins.input', side_effect=['3', '4']), patch('main.random.randint', return_value=1):
            resultado = iniciarcombate(heroe, self.enemigo(100))
        self.assertEqual(resultado, ('huida', 'Prueba', 0))
        self.assertEqual(heroe.vida, 150)

    def crear_partida(self):
        partida = Partida()
        with patch('builtins.input', side_effect=['Aurora', '2']):
            partida.crear_personaje()
        return partida

    def test_tienda_compra_y_equipa_solo_equipo(self):
        partida = self.crear_partida()
        with patch('builtins.input', side_effect=['1', '2', '3', '5']):
            partida.tienda()
        self.assertEqual(partida.heroe.oro, 50)
        self.assertEqual(len(partida.heroe.inventario), 3)
        self.assertEqual(partida.heroe.ataque, 15)
        self.assertEqual(partida.heroe.defensa, 15)
        self.assertEqual(partida.heroe.vida, 100)
        partida.heroe.oro = 0
        with patch('builtins.input', side_effect=['1', '5']):
            partida.tienda()
        self.assertEqual(len(partida.heroe.inventario), 3)

    def test_pocion_exploracion_actualiza_contador(self):
        partida = self.crear_partida()
        partida.heroe.inventario.append(PocionVida())
        with patch('builtins.input', return_value='2'):
            partida.usar_item()
        self.assertEqual(partida.estadisticas.items_uso, 0)
        with patch('builtins.input', return_value='1'):
            partida.usar_item()
        self.assertEqual(partida.estadisticas.items_uso, 1)

