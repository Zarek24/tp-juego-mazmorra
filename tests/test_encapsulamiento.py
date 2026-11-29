from soporte_monstruos import MonstruoPrueba
import contextlib
import io
import unittest
from unittest.mock import patch

from main import Guerrero, Picaro, Mago, PocionVida, Mazmorra, Partida


class EncapsulamientoTest(unittest.TestCase):
    def test_vida_y_maximo(self):
        for clase in (Guerrero, Picaro, Mago):
            with self.subTest(clase=clase.__name__):
                heroe = clase('Aurora')
                heroe.vida = -30
                self.assertEqual(heroe.vida, 0)
                heroe.vida = 999
                self.assertEqual(heroe.vida, heroe.vida_max)
                heroe.vida_max = 50
                self.assertEqual(heroe.vida, 50)
                heroe.nivel = 0
                self.assertEqual(heroe.nivel, 1)

    def test_mana_y_habilidades(self):
        mago = Mago('Aurora')
        mago.mana = 500
        self.assertEqual(mago.mana, 100)
        self.assertEqual(mago.magia(), mago.ataque * 2)
        self.assertEqual(mago.mana, 60)
        mago.mana_max = 30
        self.assertEqual(mago.mana, 30)
        mago.mana = -10
        self.assertEqual(mago.magia(), 0)
        self.assertEqual(mago.mana, 0)

    def test_pocion_y_subida_nivel(self):
        heroe = Guerrero('Aurora')
        heroe.vida -= 10
        with contextlib.redirect_stdout(io.StringIO()):
            PocionVida().aplicar_efecto(heroe)
            self.assertEqual(heroe.vida, heroe.vida_max)
            heroe.ganar_exp(100)
        self.assertEqual((heroe.nivel, heroe.vida_max, heroe.vida), (2, 170, 170))

    def test_atributos_privados_y_propiedades(self):
        partida = Partida()
        partida.crear_mazmorra('1')
        partida.gestor.agregar_heroe(Guerrero('Aurora'))
        partida.gestor.heroes[0].inventario.append(PocionVida())
        objetos = [partida, partida.gestor, partida.estadisticas,
                   partida.mazmorra, partida.mazmorra.salas[0],
                   partida.gestor.heroes[0], Mago('M'), Picaro('P'),
                   partida.gestor.heroes[0].inventario[0]]
        for objeto in objetos:
            self.assertTrue(all(k.startswith('_') and '__' in k for k in vars(objeto)))
        with self.assertRaises(AttributeError):
            partida.gestor.heroes = []
        self.assertEqual(len(partida.mazmorra.salas), 11)
        self.assertEqual(partida.mazmorra.salas[-1].tipo, 'salida')

    def test_combate_limita_vida_al_morir(self):
        from main import iniciarcombate
        heroe = Guerrero('Aurora')
        monstruo = MonstruoPrueba(**{'nombre': 'Prueba', 'hp': 1000, 'ataque': 999,
                    'defensa': 100, 'oro': 0, 'exp': 0})
        with patch('builtins.input', return_value='1'), contextlib.redirect_stdout(io.StringIO()):
            resultado = iniciarcombate(heroe, monstruo)
        self.assertEqual(resultado[0], 'derrota')
        self.assertEqual(heroe.vida, 0)


if __name__ == '__main__':
    unittest.main()

