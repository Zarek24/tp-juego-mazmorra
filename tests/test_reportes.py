import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from pandas.testing import assert_frame_equal
from main import (Partida, Est_Partida, Guerrero, PocionVida, PocionMana,
                  ElixirFuerza)


class ReportesTest(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.carpeta = temporal.name
        salida = contextlib.redirect_stdout(io.StringIO())
        salida.__enter__()
        self.addCleanup(salida.__exit__, None, None, None)
        self.partida = Partida(self.carpeta)

    def tablas(self):
        return list(self.partida.tablas_reportes().values())

    def agregar(self, clase, resultado, nivel, oro, eventos):
        estadisticas = Est_Partida()
        estadisticas.oro_total = oro
        estadisticas.historial.extend(eventos)
        self.partida.exploraciones.append({
            'heroe': 'Aurora', 'clase': clase, 'resultado': resultado,
            'nivel': nivel, 'estadisticas': estadisticas, 'mazmorra': None})

    def evento(self, monstruo='', danio=0, resultado='victoria', sala=1, tipo='monstruo'):
        return {'monstruo': monstruo, 'danio': danio, 'resultado': resultado,
                'sala': sala, 'tipo': tipo, 'vida_final': 0 if resultado == 'derrota' else 50}

    def test_sin_datos_y_menu(self):
        tablas = self.tablas()
        self.assertEqual(len(tablas), 6)
        self.assertEqual(tablas[0]['victorias'].tolist(), [0, 0, 0])
        self.assertTrue(all(t.empty for t in tablas[1:]))
        with patch('builtins.input', side_effect=['8', '3']):
            self.partida.menu()

    def test_victoria_de_mazmorra_no_es_combate_y_nivel_promedio(self):
        self.agregar('Guerrero', 'salida', 4, 20, [])
        self.agregar('Guerrero', 'derrota', 2, 0, [])
        self.agregar('Mago', 'retirado', 3, 12, [])
        tablas = self.tablas()
        self.assertEqual(tablas[0]['victorias'].tolist(), [1, 0, 0])
        self.assertEqual(tablas[4]['oro'].tolist(), [20, 0, 12])
        niveles = tablas[5].set_index('clase')['nivel_promedio'].to_dict()
        self.assertEqual(niveles, {'Guerrero': 3.0, 'Mago': 3.0})

    def test_promedios_y_letalidad_incluyen_huidas_y_cero_danio(self):
        self.agregar('Mago', 'derrota', 1, 0, [
            self.evento('Gato', 0), self.evento('Gato', 20, 'huida'),
            self.evento('Payaso', 30, 'derrota', 2),
            self.evento('', 10, 'derrota', 3, 'trampa')])
        monstruos, salas = self.tablas()[1:3]
        self.assertEqual(monstruos.set_index('monstruo')['danio_promedio'].to_dict(),
                         {'Payaso': 30.0, 'Gato': 10.0})
        self.assertEqual(salas.iloc[0]['muertes'], 1)
        self.assertEqual(salas.iloc[0]['mortalidad_pct'], 100)
        self.assertEqual(salas['muertes'].sum(), 2)
        self.assertEqual(salas['visitas'].sum(), 4)

    def test_excluye_actual_y_consultar_no_modifica_datos(self):
        self.agregar('Guerrero', 'salida', 2, 15, [self.evento('Gato', 8)])
        self.partida.estadisticas.historial.append(self.evento('Leviatan', 90))
        primera = self.tablas()
        segunda = self.tablas()
        for a, b in zip(primera, segunda):
            assert_frame_equal(a, b)
        self.assertEqual(primera[1]['monstruo'].tolist(), ['Gato'])
        self.assertNotIn('muertes', self.partida.exploraciones[0]['estadisticas'].historial[0])

    def test_cuenta_solo_consumos_exitosos_y_agrupa_heroes(self):
        for nombre in ('Uno', 'Dos'):
            heroe = Guerrero(nombre)
            self.partida.gestor.agregar_heroe(heroe)
            pocion = PocionVida()
            self.assertFalse(heroe.consumir(pocion))
            heroe.inventario.extend([pocion, PocionMana(), ElixirFuerza()])
            heroe.vida = 20
            self.assertTrue(heroe.consumir(pocion))
            self.assertFalse(heroe.consumir(heroe.inventario[0]))
            self.assertTrue(heroe.consumir(heroe.inventario[1]))
        self.assertEqual(self.tablas()[3].set_index('nombre')['cantidad'].to_dict(),
                         {'Elixir de fuerza': 2, 'Pocion de vida': 2})

    def crear_real(self):
        with patch('builtins.input', side_effect=['Aurora', '1']):
            self.partida.crear_personaje()
        self.partida.crear_mazmorra('1')
        item = ElixirFuerza()
        self.partida.heroe.inventario.append(item)
        self.partida.heroe.consumir(item)
        with patch('builtins.input', side_effect=['5', 's']):
            self.partida.exp_mazmorra()
        self.assertTrue(self.partida.guardar())

    def test_guardar_y_cargar_no_duplica_reportes_ni_consumos(self):
        self.crear_real()
        antes = self.tablas()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertTrue(otra.guardar())
        self.assertTrue(otra.cargar())
        for a, b in zip(antes, otra.tablas_reportes().values()):
            assert_frame_equal(a, b)

    def test_guardado_anterior_sin_consumos_no_inventa_detalles(self):
        self.crear_real()
        Path(self.carpeta, 'consumos.csv').unlink()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        tabla = list(otra.tablas_reportes().values())[3]
        self.assertEqual(tabla['nombre'].tolist(), ['Sin detalle (guardado anterior)'])
        self.assertEqual(tabla['cantidad'].tolist(), [1])
        self.assertTrue(otra.guardar())
        self.assertTrue(otra.cargar())

    def test_consumos_corruptos_no_reemplazan_partida(self):
        self.crear_real()
        heroe = self.partida.heroe
        for ident, nombre, cantidad in ((99, 'Elixir de fuerza', 1),
                                        (1, 'Elixir de fuerza', 2),
                                        (1, 'Inventado', 1),
                                        (1, 'Elixir de fuerza', -1)):
            pd.DataFrame([{'id_heroe': ident, 'nombre': nombre, 'cantidad': cantidad}]).to_csv(
                Path(self.carpeta, 'consumos.csv'), index=False)
            self.assertFalse(self.partida.cargar())
            self.assertIs(self.partida.heroe, heroe)

    def test_trampa_mortal_se_detecta_por_vida_final(self):
        evento = self.evento('', 10, 'trampa', 1, 'trampa')
        evento['vida_final'] = 0
        self.agregar('Guerrero', 'derrota', 1, 0, [evento])
        self.assertEqual(self.tablas()[2].iloc[0]['muertes'], 1)

    def test_cargar_formato_anterior_y_registrar_nuevos_consumos(self):
        self.crear_real()
        Path(self.carpeta, 'consumos.csv').unlink()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        item = PocionVida()
        otra.heroe.vida = 1
        otra.heroe.inventario.append(item)
        self.assertTrue(otra.heroe.consumir(item))
        self.assertTrue(otra.guardar())
        self.assertTrue(otra.cargar())
        items = list(otra.tablas_reportes().values())[3]
        self.assertEqual(items.set_index('nombre')['cantidad'].to_dict(),
                         {'Pocion de vida': 1, 'Sin detalle (guardado anterior)': 1})
