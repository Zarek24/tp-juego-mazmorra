from soporte_monstruos import MonstruoPrueba
import contextlib
import io
import unittest
from unittest.mock import patch

from main import Partida, Mazmorra, Guerrero, PocionVida


class HitoUnoTest(unittest.TestCase):
    def setUp(self):
        self.salida = io.StringIO()
        captura = contextlib.redirect_stdout(self.salida)
        captura.__enter__()
        self.addCleanup(captura.__exit__, None, None, None)

    def partida(self):
        partida = Partida()
        with patch('builtins.input', side_effect=['Aurora', '1']):
            partida.crear_personaje()
        partida.crear_mazmorra('1')
        return partida

    def test_regenerar_reemplaza_salas_y_reinicia_estado(self):
        mazmorra = Mazmorra(10)
        sala_anterior = mazmorra.prox_sala()
        sala_anterior.visitada = True
        mazmorra.completada = True
        mazmorra.gen_mazmorra()
        self.assertEqual(mazmorra.pos_actual, 0)
        self.assertFalse(mazmorra.completada)
        self.assertEqual(len(mazmorra.salas), 10)
        self.assertIsNot(mazmorra.salas[0], sala_anterior)
        self.assertTrue(all(not sala.visitada for sala in mazmorra.salas))
        self.assertEqual(sum(sala.tipo == 'salida' for sala in mazmorra.salas), 1)
        with self.assertRaises(ValueError):
            Mazmorra(9)

    def test_victoria_completa_e_historial(self):
        partida = self.partida()
        with patch.object(Mazmorra, 'elegir_camino', return_value='descanso'):
            with patch('builtins.input', side_effect=['1'] * 11):
                partida.exp_mazmorra()
        self.assertTrue(partida.mazmorra.completada)
        self.assertEqual(partida.estadisticas.salas_exp, 11)
        self.assertEqual(len(partida.estadisticas.historial), 11)
        self.assertEqual(partida.estadisticas.historial[-1]['resultado'], 'salida')
        self.assertEqual(partida.heroe.partidas_jugadas, 1)
        self.assertEqual(partida.exploraciones[0]['resultado'], 'salida')
        partida.exp_mazmorra()
        self.assertEqual(partida.heroe.partidas_jugadas, 1)

    def test_derrota_por_trampa(self):
        partida = self.partida()
        partida.heroe.vida = 1
        with patch.object(Mazmorra, 'elegir_camino', return_value='trampa'):
            with patch('builtins.input', return_value='1'):
                partida.exp_mazmorra()
        self.assertEqual(partida.heroe.vida, 0)
        self.assertEqual(partida.estadisticas.salas_exp, 1)
        self.assertEqual(partida.estadisticas.historial[0]['tipo'], 'trampa')
        self.assertIn('Derrotado', partida.heroe.ultimo_resultado)
        posicion = partida.mazmorra.pos_actual
        partida.mazmorra.expl_sala(partida.heroe)
        self.assertEqual(partida.mazmorra.pos_actual, posicion)

    def test_consumible_en_combate_y_recompensa_no_es_tesoro(self):
        partida = self.partida()
        partida.heroe.vida = 100
        partida.heroe.inventario.append(PocionVida())
        enemigo = MonstruoPrueba(**{'nombre': 'Prueba', 'hp': 5, 'ataque': 11,
                   'defensa': 0, 'oro': 100, 'exp': 0})
        with patch.object(Mazmorra, 'elegir_camino', return_value='monstruo'):
            with patch('main.generarMonstruo', return_value=enemigo):
                with patch('builtins.input', side_effect=['1', '3', '1', '1', '5', 's']):
                    partida.exp_mazmorra()
        self.assertEqual(partida.estadisticas.items_uso, 1)
        self.assertEqual(partida.estadisticas.oro_total, 100)
        self.assertEqual(partida.estadisticas.historial[0]['danio'], 1)
        self.assertIn('Tesoro mas valioso: 0', self.salida.getvalue())

    def test_retirada_conserva_reportes_anteriores(self):
        partida = self.partida()
        for _ in range(2):
            with patch('builtins.input', side_effect=['5', 's']):
                partida.exp_mazmorra()
            partida.mazmorra.gen_mazmorra()
        self.assertEqual(len(partida.exploraciones), 2)
        self.assertIsNot(partida.exploraciones[0]['estadisticas'], partida.exploraciones[1]['estadisticas'])
        self.assertEqual(partida.heroe.partidas_jugadas, 2)
        partida.ver_historial()
        self.assertIn('Exploracion 2:', self.salida.getvalue())

    def test_sin_preparacion_no_inicia(self):
        partida = Partida()
        partida.exp_mazmorra()
        self.assertEqual(partida.exploraciones, [])

    def test_consumir_equipo_o_item_ajeno_no_aplica_efecto(self):
        heroe = Guerrero('A')
        self.assertFalse(heroe.consumir(PocionVida()))
        self.assertEqual(heroe.items_usados, 0)

