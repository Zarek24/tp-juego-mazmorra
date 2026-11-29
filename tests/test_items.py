from soporte_monstruos import MonstruoPrueba
import contextlib
import io
import unittest
from unittest.mock import patch

from main import (Item, PocionVida, PocionMana, ElixirFuerza, Arma,
                  Armadura, Guerrero, Mago, Partida, usar_consumible,
                  iniciarcombate)


class ItemsTest(unittest.TestCase):
    def setUp(self):
        salida = contextlib.redirect_stdout(io.StringIO())
        salida.__enter__()
        self.addCleanup(salida.__exit__, None, None, None)

    def test_item_abstracto(self):
        with self.assertRaises(TypeError):
            Item('Objeto', 'objeto', 5)

    def test_efectos_y_limites(self):
        mago = Mago('A')
        mago.vida = 90
        mago.mana = 90
        for item in (PocionVida(), PocionMana(), ElixirFuerza(), Arma('Baculo'), Armadura('Tunica')):
            self.assertTrue(item.aplicar_efecto(mago))
            self.assertTrue(all(k.startswith('_Item__') for k in vars(item)))
        self.assertEqual((mago.vida, mago.mana, mago.ataque, mago.defensa), (100, 100, 25, 10))

    def test_mana_no_se_consume_en_heroe_sin_mana(self):
        heroe = Guerrero('A')
        pocion = PocionMana()
        heroe.inventario.append(pocion)
        with patch('builtins.input', return_value='1'):
            self.assertFalse(usar_consumible(heroe))
        self.assertEqual(heroe.inventario, [pocion])

    def test_equipo_no_aparece_entre_consumibles(self):
        heroe = Guerrero('A')
        arma = Arma('Espada')
        elixir = ElixirFuerza()
        heroe.inventario.extend([arma, elixir])
        with patch('builtins.input', return_value='1'):
            self.assertTrue(usar_consumible(heroe))
        self.assertEqual(heroe.inventario, [arma])
        self.assertEqual(heroe.ataque, 25)

    def test_tienda_nuevos_consumibles_y_contador(self):
        partida = Partida()
        with patch('builtins.input', side_effect=['A', '3']):
            partida.crear_personaje()
        with patch('builtins.input', side_effect=['4', '5', '6']):
            partida.tienda()
        self.assertEqual(partida.heroe.oro, 5)
        self.assertEqual(partida.heroe.ataque, 15)
        partida.heroe.mana = 20
        with patch('builtins.input', return_value='1'):
            partida.usar_item()
        self.assertEqual(partida.heroe.mana, 60)
        with patch('builtins.input', return_value='1'):
            partida.usar_item()
        self.assertEqual(partida.heroe.ataque, 20)
        self.assertEqual(partida.estadisticas.items_uso, 2)
        self.assertEqual(partida.heroe.inventario, [])

    def test_mana_y_elixir_en_combate(self):
        for item in (PocionMana(), ElixirFuerza()):
            mago = Mago('A')
            mago.mana = 0
            mago.inventario.append(item)
            enemigo = MonstruoPrueba(**{'nombre': 'Prueba', 'hp': 100, 'ataque': 6,
                       'defensa': 0, 'oro': 0, 'exp': 0})
            with patch('builtins.input', side_effect=['3', '1', '4']), patch('main.random.randint', return_value=1):
                resultado = iniciarcombate(mago, enemigo)
            self.assertEqual(resultado[0], 'huida')
            self.assertEqual(mago.inventario, [])
            self.assertEqual(mago.vida, 99)
            if isinstance(item, PocionMana):
                self.assertEqual(mago.mana, 40)
            else:
                self.assertEqual(mago.ataque, 20)

