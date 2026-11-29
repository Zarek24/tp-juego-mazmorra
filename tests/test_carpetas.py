import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from main import Partida


class CarpetasTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.raiz = self.base/'saves'
        self.texto = io.StringIO()
        captura = contextlib.redirect_stdout(self.texto)
        captura.__enter__()
        self.addCleanup(captura.__exit__, None, None, None)

    def crear(self, nombre='Aurora', carpeta=None):
        partida = Partida(carpeta, raiz=str(self.raiz))
        with patch('builtins.input', side_effect=[nombre,'1']):
            partida.crear_personaje()
        partida.crear_mazmorra('1')
        return partida

    def contenido(self, carpeta):
        return {p.name:p.read_bytes() for p in Path(carpeta).glob('*.csv')}

    def test_crea_subcarpeta_y_archivos(self):
        partida = self.crear()
        self.assertTrue(partida.guardar())
        self.assertEqual(Path(partida.carpeta_guardado), self.raiz/'partida1')
        self.assertEqual(len(list((self.raiz/'partida1').glob('*.csv'))),10)
        self.assertEqual(list(self.base.glob('*.csv')),[])

    def test_nueva_partida_no_pisa_la_anterior(self):
        uno = self.crear('Uno')
        self.assertTrue(uno.guardar())
        anterior = self.contenido(uno.carpeta_guardado)
        dos = self.crear('Dos')
        dos.nuevo_guardado()
        self.assertTrue(dos.guardar())
        self.assertEqual(Path(dos.carpeta_guardado),self.raiz/'partida2')
        self.assertEqual(self.contenido(uno.carpeta_guardado),anterior)

    def test_guardado_con_nombre_y_seleccion_de_carga(self):
        partida = self.crear('Nombre propio')
        with patch('builtins.input',return_value='mi_partida'):
            self.assertTrue(partida.guardar_como())
        otra = Partida(raiz=str(self.raiz))
        with patch('builtins.input',return_value='1'):
            self.assertTrue(otra.elegir_carga())
        self.assertEqual(otra.heroe.nombre,'Nombre propio')
        self.assertEqual(Path(otra.carpeta_guardado),self.raiz/'mi_partida')
        self.assertTrue(otra.guardar())
        self.assertFalse((self.raiz/'partida1').exists())

    def test_rechaza_nombres_fuera_de_saves(self):
        partida = self.crear()
        anterior = partida.carpeta_guardado
        for nombre in ('../afuera','/tmp/prueba','a/b',r'a\b','..','_respaldo_anterior'):
            with patch('builtins.input',return_value=nombre):
                self.assertFalse(partida.guardar_como())
            self.assertEqual(partida.carpeta_guardado,anterior)
        self.assertFalse(self.raiz.exists())

    def test_sobrescritura_se_puede_cancelar(self):
        partida = self.crear('Uno')
        self.assertTrue(partida.guardar())
        anterior = self.contenido(partida.carpeta_guardado)
        otra = self.crear('Dos')
        otra.nuevo_guardado()
        destino_previo = otra.carpeta_guardado
        with patch('builtins.input',side_effect=['partida1','n']):
            self.assertFalse(otra.guardar_como())
        self.assertEqual(otra.carpeta_guardado,destino_previo)
        self.assertEqual(self.contenido(partida.carpeta_guardado),anterior)

    def test_cancelar_carga_conserva_estado(self):
        partida = self.crear()
        self.assertTrue(partida.guardar())
        heroe,carpeta = partida.heroe,partida.carpeta_guardado
        with patch('builtins.input',return_value='0'):
            self.assertFalse(partida.elegir_carga())
        self.assertIs(partida.heroe,heroe)
        self.assertEqual(partida.carpeta_guardado,carpeta)

    def test_carga_invalida_restaurara_carpeta_anterior(self):
        partida = self.crear()
        self.assertTrue(partida.guardar())
        (Path(partida.carpeta_guardado)/'items.csv').unlink()
        otra = self.crear('Otra')
        otra.nuevo_guardado()
        heroe,carpeta = otra.heroe,otra.carpeta_guardado
        with patch('builtins.input',return_value='1'):
            self.assertFalse(otra.elegir_carga())
        self.assertIs(otra.heroe,heroe)
        self.assertEqual(otra.carpeta_guardado,carpeta)

    def test_migra_csv_antiguos_con_respaldo_exacto(self):
        vieja = self.base/'vieja'
        anterior = self.crear('Antigua',str(vieja))
        self.assertTrue(anterior.guardar())
        (vieja/"consumos.csv").unlink()
        bytes_originales = self.contenido(vieja)
        nueva = Partida(raiz=str(self.raiz))
        self.assertTrue(nueva.migrar_antiguo(str(vieja)))
        self.assertEqual(nueva.heroe.nombre,'Antigua')
        self.assertEqual(list(vieja.glob('*.csv')),[])
        self.assertEqual(self.contenido(self.raiz/'_respaldo_anterior'),bytes_originales)
        recarga = Partida(str(self.raiz/'partida1'))
        self.assertTrue(recarga.cargar())
        self.assertEqual(recarga.heroe.nombre,'Antigua')
        with patch('builtins.input',return_value='0'):
            nueva.elegir_carga()
        self.assertNotIn('1. _respaldo',self.texto.getvalue())

    def test_migracion_no_pisa_partida1_existente(self):
        actual = self.crear('Actual')
        self.assertTrue(actual.guardar())
        copia = self.contenido(actual.carpeta_guardado)
        vieja = self.base/'vieja'
        anterior = self.crear('Antigua',str(vieja))
        self.assertTrue(anterior.guardar())
        self.assertFalse(actual.migrar_antiguo(str(vieja)))
        self.assertEqual(self.contenido(actual.carpeta_guardado),copia)
        self.assertTrue((vieja/'control.csv').exists())

    def test_no_crea_guardado_vacio_al_salir_o_guardar_desde_inicio(self):
        actual = self.crear('Existente')
        self.assertTrue(actual.guardar())
        copia = self.contenido(actual.carpeta_guardado)
        vacia = Partida(raiz=str(self.raiz))
        self.assertFalse(vacia.guardar_como())
        with patch('builtins.input',return_value='3'):
            vacia.menu()
        self.assertEqual(self.contenido(actual.carpeta_guardado),copia)

    def test_error_moviendo_respaldo_no_pierde_la_copia_migrada(self):
        vieja = self.base/'vieja'
        anterior = self.crear('Antigua',str(vieja))
        self.assertTrue(anterior.guardar())
        nueva = Partida(raiz=str(self.raiz))
        with patch('main.os.rename',side_effect=OSError):
            self.assertTrue(nueva.migrar_antiguo(str(vieja)))
        otra = Partida(str(self.raiz/'partida1'))
        self.assertTrue(otra.cargar())
        self.assertTrue((vieja/'control.csv').exists())

    def test_error_guardando_no_cambia_destino_actual(self):
        partida = self.crear()
        anterior = partida.carpeta_guardado
        self.raiz.write_text('No es una carpeta')
        with patch('builtins.input',return_value='prueba'):
            self.assertFalse(partida.guardar_como())
        self.assertEqual(partida.carpeta_guardado,anterior)
