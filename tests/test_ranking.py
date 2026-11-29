import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from pandas.testing import assert_frame_equal
from main import Partida, Guerrero, Mago, Mazmorra


class RankingTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.carpeta = temp.name
        self.salida = io.StringIO()
        captura = contextlib.redirect_stdout(self.salida)
        captura.__enter__()
        self.addCleanup(captura.__exit__, None, None, None)
        self.partida = Partida(self.carpeta)

    def victoria_real(self):
        with patch('builtins.input', side_effect=['Aurora', '1']):
            self.partida.crear_personaje()
        self.partida.crear_mazmorra('1')
        with patch('builtins.input', return_value='1'), patch.object(
                Mazmorra, 'elegir_camino', return_value='descanso'):
            self.partida.exp_mazmorra()
        self.assertEqual(self.partida.heroe.victorias, 1)
        self.assertTrue(self.partida.guardar())

    def test_sin_heroes_y_opcion_del_menu(self):
        self.assertTrue(self.partida.gestor.tabla_ranking().empty)
        with patch('builtins.input', side_effect=['10', '3']):
            self.partida.menu()
        self.assertIn('No hay heroes registrados.', self.salida.getvalue())
        self.assertEqual(list(Path(self.carpeta).iterdir()), [])

    def test_orden_por_victorias_nivel_y_oro(self):
        for nombre, victorias, nivel, oro in [('Nivel', 1, 9, 100),
                                             ('Primero', 2, 1, 0),
                                             ('Oro', 1, 9, 200),
                                             ('Ultimo', 0, 20, 999)]:
            h = Guerrero(nombre)
            for i in range(victorias):
                h.registrar_fin(1, oro if i == 0 else 0, 'salida')
            h.nivel = nivel
            self.partida.gestor.agregar_heroe(h)
        tabla = self.partida.gestor.tabla_ranking()
        self.assertEqual(tabla.heroe.tolist(), ['Primero', 'Oro', 'Nivel', 'Ultimo'])
        self.assertEqual(tabla.puesto.tolist(), [1, 2, 3, 4])
        self.assertEqual([h.nombre for h in self.partida.gestor.heroes],
                         ['Nivel', 'Primero', 'Oro', 'Ultimo'])

    def test_retirada_y_derrota_no_suman_victorias_y_el_atributo_es_privado(self):
        h = Guerrero('Prueba')
        h.registrar_fin(2, 10, 'retirado')
        h.registrar_fin(1, 0, 'derrota')
        self.assertEqual((h.partidas_jugadas, h.victorias, h.total_oro), (2, 0, 10))
        self.assertIn('_Heroe__victorias', vars(h))
        with self.assertRaises(AttributeError):
            h.victorias = 99

    def test_empates_estables_y_homonimos_no_se_agrupan(self):
        for clase in (Guerrero, Guerrero, Mago):
            self.partida.gestor.agregar_heroe(clase('Igual'))
        tabla = self.partida.gestor.tabla_ranking()
        self.assertEqual(tabla.id_heroe.tolist(), [1, 2, 3])
        self.assertEqual(len(tabla), 3)
        assert_frame_equal(tabla, self.partida.gestor.tabla_ranking())

    def test_victoria_persiste_incluso_despues_de_renombrar(self):
        self.victoria_real()
        self.partida.heroe.nombre = 'Nuevo nombre'
        self.partida.guardar()
        antes = self.partida.gestor.tabla_ranking()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertTrue(otra.guardar())
        self.assertTrue(otra.cargar())
        assert_frame_equal(antes, otra.gestor.tabla_ranking())
        self.assertEqual(otra.heroe.victorias, 1)

    def test_formato_anterior_recupera_victorias_sin_ambiguedad(self):
        self.victoria_real()
        ruta = Path(self.carpeta, 'heroes.csv')
        tabla = pd.read_csv(ruta).drop(columns='victorias')
        tabla.to_csv(ruta, index=False)
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.heroe.victorias, 1)
        self.assertTrue(otra.guardar())
        self.assertIn('victorias', pd.read_csv(ruta).columns)

    def test_formato_anterior_ambiguo_no_atribuye_victorias_a_otro_heroe(self):
        self.victoria_real()
        self.partida.gestor.agregar_heroe(Guerrero('Aurora'))
        self.partida.guardar()
        ruta = Path(self.carpeta, 'heroes.csv')
        pd.read_csv(ruta).drop(columns='victorias').to_csv(ruta, index=False)
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual([h.victorias for h in otra.gestor.heroes], [0, 0])
        self.assertIn('no se pueden atribuir', self.salida.getvalue())

    def test_rechaza_contadores_corruptos_sin_reemplazar_partida(self):
        self.victoria_real()
        ruta = Path(self.carpeta, 'heroes.csv')
        tabla = pd.read_csv(ruta)
        heroe = self.partida.heroe
        for valor in (-1, 2, ''):
            corrupta = tabla.copy().astype({'victorias': str})
            corrupta.loc[0, 'victorias'] = str(valor)
            corrupta.to_csv(ruta, index=False)
            self.assertFalse(self.partida.cargar())
            self.assertIs(self.partida.heroe, heroe)
