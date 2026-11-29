import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from main import Partida, Est_Partida


class GraficosTest(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.carpeta = temporal.name
        self.salida = io.StringIO()
        captura = contextlib.redirect_stdout(self.salida)
        captura.__enter__()
        self.addCleanup(captura.__exit__, None, None, None)
        self.partida = Partida(self.carpeta)
        self.figuras = []
        mostrar = patch('main.plt.show', side_effect=lambda: self.figuras.append(plt.gcf()))
        mostrar.start()
        self.addCleanup(mostrar.stop)
        self.addCleanup(plt.close, 'all')

    def agregar(self, clase, resultado, oro, eventos):
        estadisticas = Est_Partida()
        estadisticas.oro_total = oro
        estadisticas.historial.extend(eventos)
        self.partida.exploraciones.append({'heroe': 'Aurora', 'clase': clase,
            'resultado': resultado, 'nivel': 2, 'estadisticas': estadisticas, 'mazmorra': None})

    def datos(self):
        self.agregar('Mago', 'salida', 20, [
            {'sala': 1, 'tipo': 'monstruo', 'vida_final': 80, 'monstruo': 'Gato', 'danio': 20},
            {'sala': 2, 'tipo': 'salida', 'vida_final': 80, 'monstruo': '', 'danio': 0}])
        self.agregar('Guerrero', 'derrota', 0, [
            {'sala': 1, 'tipo': 'monstruo', 'vida_final': 0, 'monstruo': 'Payaso', 'danio': 100}])

    def eje(self):
        return self.figuras[-1].axes[0]

    def test_cinco_png_reales_y_cierre_de_figuras(self):
        self.datos()
        for opcion in ('1', '2', '3', '4', '5'):
            ruta = self.partida.graficar(opcion, numero=1)
            self.assertEqual(Path(ruta).parent, Path(self.carpeta, 'graficos'))
            self.assertEqual(Path(ruta).read_bytes()[:8], b'\x89PNG\r\n\x1a\n')
            self.assertGreater(Path(ruta).stat().st_size, 5000)
            self.assertEqual(plt.get_fignums(), [])
        self.assertEqual(len(list(Path(self.carpeta, 'graficos').glob('*.png'))), 5)
        self.assertEqual(list(Path(self.carpeta).glob('*.csv')), [])

    def test_victorias_y_top_monstruos_coinciden_con_reportes(self):
        self.datos()
        self.partida.graficar('1')
        self.assertEqual([p.get_height() for p in self.eje().patches], [0, 0, 1])
        self.partida.graficar('4')
        self.assertEqual([p.get_height() for p in self.eje().patches], [100, 20])
        self.assertEqual([t.get_text() for t in self.eje().get_xticklabels()], ['Payaso', 'Gato'])

    def test_pastel_cuenta_solo_salas_visitadas_finalizadas(self):
        self.datos()
        self.partida.estadisticas.historial.append({'sala': 1, 'tipo': 'trampa'})
        self.partida.graficar('2')
        textos = [t.get_text() for t in self.eje().texts]
        self.assertIn('monstruo', textos)
        self.assertIn('66.7%', textos)
        self.assertIn('33.3%', textos)
        self.assertNotIn('trampa', textos)

    def test_vida_de_la_exploracion_elegida_incluye_muerte(self):
        self.datos()
        self.partida.graficar('3', numero=2)
        linea = self.eje().lines[0]
        self.assertEqual(list(linea.get_xdata()), [1])
        self.assertEqual(list(linea.get_ydata()), [0])
        self.assertEqual(self.eje().get_ylim()[0], 0)

    def test_histograma_no_duplica_partida_actual(self):
        self.datos()
        self.partida.estadisticas.oro_total = 999
        self.partida.graficar('5')
        self.assertEqual(sum(p.get_height() for p in self.eje().patches), 2)
        self.assertLess(self.eje().get_xlim()[1], 100)

    def test_sin_historial_y_sin_encuentros(self):
        for opcion in ('1', '2', '3', '4', '5'):
            self.assertIsNone(self.partida.graficar(opcion))
        self.agregar('Mago', 'retirado', 0, [])
        for opcion in ('2', '3', '4'):
            self.assertIsNone(self.partida.graficar(opcion, numero=1))
        self.assertFalse(Path(self.carpeta, 'graficos').exists())
        self.assertEqual(self.figuras, [])
        self.assertIsNotNone(self.partida.graficar('1'))
        self.assertIsNotNone(self.partida.graficar('5'))

    def test_seleccion_cancelacion_y_entrada_invalida(self):
        self.datos()
        for respuesta in ('3', '0', '-1', 'abc', '99'):
            with patch('builtins.input', return_value=respuesta):
                self.assertIsNone(self.partida.graficar('3'))
        with patch('builtins.input', return_value='2'):
            self.assertIsNotNone(self.partida.graficar('3'))
        self.assertIsNone(self.partida.graficar('99'))

    def test_menu_vuelve_sin_modificar_guardado(self):
        with patch('builtins.input', side_effect=['9', '99', '6', '3']):
            self.partida.menu()
        self.assertEqual(list(Path(self.carpeta).iterdir()), [])

    def test_error_escritura_no_deja_figuras_abiertas(self):
        self.datos()
        Path(self.carpeta, 'graficos').write_text('No es una carpeta')
        self.assertIsNone(self.partida.graficar('1'))
        self.assertEqual(plt.get_fignums(), [])
        self.assertIn('No se pudo guardar', self.salida.getvalue())

    def test_repetir_grafico_no_duplica_archivos(self):
        self.datos()
        self.assertEqual(self.partida.graficar('1'), self.partida.graficar('1'))
        self.assertEqual(len(list(Path(self.carpeta, 'graficos').glob('*.png'))), 1)
        self.assertEqual(len(self.partida.exploraciones), 2)
