import contextlib
import io
import unittest
from unittest.mock import patch

from main import Partida, PocionMana, ElixirFuerza


class TiendaTest(unittest.TestCase):
    def ejecutar(self, rol, opciones):
        partida = Partida()
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            with patch('builtins.input', side_effect=['Aurora', rol]):
                partida.crear_personaje()
            partida.heroe.oro = 100
            with patch('builtins.input', side_effect=opciones):
                partida.tienda()
        return partida, salida.getvalue()

    def test_guerrero_y_picaro_sin_mana_y_salida_al_final(self):
        for rol in ('1', '2'):
            partida, salida = self.ejecutar(rol, ['4', '5'])
            self.assertNotIn('Pocion de mana', salida)
            self.assertLess(salida.index('4. Elixir'), salida.index('5. Salir'))
            self.assertIsInstance(partida.heroe.inventario[0], ElixirFuerza)
            self.assertEqual(partida.heroe.oro, 80)

    def test_mago_con_mana_y_salida_al_final(self):
        partida, salida = self.ejecutar('3', ['4', '6'])
        self.assertLess(salida.index('4. Pocion de mana'), salida.index('5. Elixir'))
        self.assertLess(salida.index('5. Elixir'), salida.index('6. Salir'))
        self.assertIsInstance(partida.heroe.inventario[0], PocionMana)
        self.assertEqual(partida.heroe.oro, 90)

    def test_entradas_invalidas_no_compran(self):
        partida, salida = self.ejecutar('1', ['0', '-1', 'abc', '6', '5'])
        self.assertEqual(partida.heroe.inventario, [])
        self.assertEqual(partida.heroe.oro, 100)
        self.assertEqual(salida.count('Opcion invalida'), 4)

    def test_compras_repetidas_son_objetos_independientes(self):
        partida, _ = self.ejecutar('1', ['1', '1', '5'])
        primero, segundo = partida.heroe.inventario
        self.assertIsNot(primero, segundo)
        self.assertEqual(partida.heroe.oro, 80)
