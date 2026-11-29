import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from main import (Partida, Mazmorra, Guerrero, Picaro, Mago, PocionVida,
                  PocionMana, ElixirFuerza, Arma, Armadura, vic_clase)


class PersistenciaTest(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.carpeta = carpeta.name
        captura = contextlib.redirect_stdout(io.StringIO())
        captura.__enter__()
        self.addCleanup(captura.__exit__, None, None, None)
        copia = {nombre: valores.copy() for nombre, valores in vic_clase.items()}
        self.addCleanup(lambda: vic_clase.update(copia))

    def crear(self, clase='3', nombre='Aurora'):
        partida = Partida(self.carpeta)
        with patch('builtins.input', side_effect=[nombre, clase]):
            partida.crear_personaje()
        partida.crear_mazmorra('1')
        return partida

    def test_primera_ejecucion_sin_archivos(self):
        partida = Partida(self.carpeta)
        self.assertFalse(partida.cargar())
        self.assertEqual(partida.gestor.heroes, [])

    def test_estado_vacio_y_archivos_con_cabeceras(self):
        partida = Partida(self.carpeta)
        self.assertTrue(partida.guardar())
        nombres = {p.name for p in Path(self.carpeta).glob('*.csv')}
        self.assertEqual(nombres, {'heroes.csv','items.csv','mazmorras.csv','salas.csv',
                                  'rutas.csv','partidas.csv','eventos.csv','clases.csv','control.csv',
                                  'consumos.csv','combates.csv'})
        for nombre in nombres:
            self.assertNotIn('Unnamed: 0', pd.read_csv(Path(self.carpeta)/nombre).columns)
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertIsNone(otra.heroe)
        self.assertIsNone(otra.mazmorra)

    def test_tres_clases_nombres_duplicados_y_texto_csv(self):
        partida = self.crear('1', 'NA, "Aurora"')
        for clase in ('2','3'):
            with patch('builtins.input', side_effect=['NA, "Aurora"', clase]):
                partida.crear_personaje()
        self.assertTrue(partida.guardar())
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual([type(h) for h in otra.gestor.heroes], [Guerrero,Picaro,Mago])
        self.assertTrue(all(h.nombre == 'NA, "Aurora"' for h in otra.gestor.heroes))
        self.assertIs(otra.heroe, otra.gestor.heroes[-1])

    def test_no_reequipa_al_cargar_y_conserva_mana(self):
        partida = self.crear()
        h = partida.heroe
        for item in (Arma('Báculo, "único"'), Armadura('Túnica'), ElixirFuerza()):
            item.aplicar_efecto(h)
            if not item.consumible:
                h.inventario.append(item)
        h.inventario.extend([PocionVida(),PocionMana(),ElixirFuerza()])
        h.vida, h.mana = 64, 17
        antes = h.a_fila(1)
        self.assertTrue(partida.guardar())
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.heroe.a_fila(1), antes)
        self.assertEqual([type(i) for i in otra.heroe.inventario],
                         [Arma,Armadura,PocionVida,PocionMana,ElixirFuerza])
        self.assertEqual(otra.heroe.inventario[0].nombre, 'Báculo, "único"')
        self.assertTrue(otra.guardar())
        tercera = Partida(self.carpeta)
        self.assertTrue(tercera.cargar())
        self.assertEqual(tercera.heroe.ataque, antes['ataque'])

    def test_pausa_conserva_rutas_salas_y_contadores(self):
        partida = self.crear()
        # Recorrer una sala con eleccion real para consumir una ruta.
        with patch('builtins.input', side_effect=['1','1','6']), patch('main.random.randint', return_value=1):
            partida.exp_mazmorra()
        self.assertEqual(partida.heroe.partidas_jugadas, 0)
        antes = partida.mazmorra.datos_csv(1)
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.mazmorra.datos_csv(1), antes)
        self.assertEqual(otra.estadisticas.historial, partida.estadisticas.historial)
        with patch('builtins.input', side_effect=['5','s']):
            otra.continuar()
        self.assertEqual(otra.heroe.partidas_jugadas, 1)
        self.assertEqual(otra.estadisticas.salas_exp, 1)
        self.assertEqual(len(otra.exploraciones), 1)
        self.assertTrue(otra.guardar())

    def test_continuar_hasta_salida_no_duplica_historial(self):
        partida = self.crear()
        with patch.object(Mazmorra, 'elegir_camino', return_value='descanso'):
            with patch('builtins.input', side_effect=['1','1','6']):
                partida.exp_mazmorra()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        with patch.object(Mazmorra, 'elegir_camino', return_value='descanso'):
            with patch('builtins.input', side_effect=['1']*9):
                otra.continuar()
        self.assertEqual(otra.estadisticas.salas_exp, 11)
        self.assertEqual(len(otra.estadisticas.historial), 11)
        self.assertEqual(otra.heroe.partidas_jugadas, 1)
        self.assertTrue(otra.guardar())
        ultima = Partida(self.carpeta)
        self.assertTrue(ultima.cargar())
        self.assertTrue(ultima.mazmorra.completada)
        self.assertEqual(ultima.exploraciones[0]['resultado'], 'salida')

    def test_multiples_mazmorras_e_historial_persisten(self):
        partida = self.crear()
        for _ in range(2):
            with patch.object(Mazmorra, 'elegir_camino', return_value='descanso'):
                with patch('builtins.input', side_effect=['1','5','s']):
                    partida.exp_mazmorra()
            partida.crear_mazmorra('2')
        self.assertTrue(partida.guardar())
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(len(otra.exploraciones), 2)
        self.assertEqual(otra.heroe.partidas_jugadas, 2)
        self.assertIsNot(otra.exploraciones[0]['mazmorra'], otra.exploraciones[1]['mazmorra'])
        self.assertEqual(otra.exploraciones[0]['mazmorra'].pos_actual, 1)
        self.assertEqual(otra.mazmorra.pos_actual, 0)
        self.assertEqual(otra.mazmorra.num_salas, 15)

    def test_victorias_por_clase_persisten(self):
        partida = self.crear()
        vic_clase['Mago'].update({'jug': 4, 'vic': 3})
        self.assertTrue(partida.guardar())
        vic_clase['Mago'].update({'jug': 0, 'vic': 0})
        self.assertTrue(Partida(self.carpeta).cargar())
        self.assertEqual(vic_clase['Mago'], {'jug': 4, 'vic': 3})

    def test_archivo_incompleto_no_reemplaza_estado(self):
        partida = self.crear()
        self.assertTrue(partida.guardar())
        Path(self.carpeta, 'items.csv').unlink()
        anterior = partida.heroe
        self.assertFalse(partida.cargar())
        self.assertIs(partida.heroe, anterior)

    def test_csv_invalido_no_reemplaza_estado(self):
        partida = self.crear()
        self.assertTrue(partida.guardar())
        ruta = Path(self.carpeta, 'heroes.csv')
        tabla = pd.read_csv(ruta)
        tabla.loc[0, 'vida'] = -100
        tabla.to_csv(ruta, index=False)
        anterior = partida.heroe
        self.assertFalse(partida.cargar())
        self.assertIs(partida.heroe, anterior)

    def test_referencia_invalida_no_reemplaza_estado(self):
        partida = self.crear()
        partida.heroe.inventario.append(PocionVida())
        self.assertTrue(partida.guardar())
        ruta = Path(self.carpeta, 'items.csv')
        tabla = pd.read_csv(ruta)
        tabla.loc[0, 'id_heroe'] = 999
        tabla.to_csv(ruta, index=False)
        anterior = partida.heroe
        self.assertFalse(partida.cargar())
        self.assertIs(partida.heroe, anterior)

    def test_preparacion_guarda_y_no_entra_a_explorar(self):
        partida = self.crear()
        with patch('builtins.input', return_value='7'):
            partida.preparar()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.mazmorra.pos_actual, 0)
        self.assertEqual(otra.heroe.partidas_jugadas, 0)

    def test_salida_del_menu_guarda(self):
        partida = self.crear()
        with patch('builtins.input', return_value='3'):
            partida.menu()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.heroe.nombre, partida.heroe.nombre)

    def test_guardar_en_archivo_informa_error(self):
        ruta = Path(self.carpeta, 'es_un_archivo')
        ruta.write_text('No es una carpeta')
        partida = Partida(str(ruta))
        self.assertFalse(partida.guardar())

    def test_pausa_y_continuacion_no_duplican_oro_o_consumibles(self):
        partida = self.crear()
        partida.heroe.vida = 50
        partida.heroe.inventario.append(PocionVida())
        with patch.object(Mazmorra, 'elegir_camino', return_value='tesoro'):
            with patch('builtins.input', side_effect=['4','1','1','6']):
                with patch('main.random.randint', side_effect=[10,100]):
                    partida.exp_mazmorra()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.estadisticas.oro_total, 10)
        self.assertEqual(otra.estadisticas.items_uso, 1)
        otra.heroe.inventario.append(PocionVida())
        with patch('builtins.input', side_effect=['4','1','5','s']):
            otra.continuar()
        self.assertEqual(otra.estadisticas.oro_total, 10)
        self.assertEqual(otra.estadisticas.items_uso, 2)
        self.assertEqual(otra.heroe.partidas_jugadas, 1)
        self.assertTrue(otra.guardar())
        ultima = Partida(self.carpeta)
        self.assertTrue(ultima.cargar())
        self.assertEqual(ultima.exploraciones[0]['estadisticas'].items_uso, 2)
        self.assertEqual(ultima.heroe.total_oro, 10)

    def test_cabecera_incorrecta_no_reemplaza_estado(self):
        partida = self.crear()
        self.assertTrue(partida.guardar())
        Path(self.carpeta, 'items.csv').write_text('columna_incorrecta\n')
        anterior = partida.heroe
        self.assertFalse(partida.cargar())
        self.assertIs(partida.heroe, anterior)
