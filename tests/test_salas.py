import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from main import (Sala, SalaPendiente, SalaDescanso, SalaTrampa, SalaTesoro,
                  SalaMonstruo, SalaSalida, Mazmorra, Guerrero, Mago, Partida,
                  Gato, PocionVida)


class SalasTest(unittest.TestCase):
    def setUp(self):
        captura = contextlib.redirect_stdout(io.StringIO())
        captura.__enter__()
        self.addCleanup(captura.__exit__, None, None, None)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.carpeta = temp.name

    def test_base_abstracta_y_subclases_concretas(self):
        with self.assertRaises(TypeError):
            Sala(1, 'trampa', 1)
        for clase in (SalaPendiente, SalaDescanso, SalaTrampa, SalaTesoro, SalaMonstruo):
            self.assertIsInstance(clase(1, 1), Sala)
        self.assertIsInstance(SalaSalida(11), Sala)

    def test_atributos_privados_y_tipo_no_modificable(self):
        for clase in (SalaPendiente, SalaDescanso, SalaTrampa, SalaTesoro, SalaMonstruo):
            sala = clase(1, 1)
            self.assertTrue(all(k.startswith('_Sala__') for k in vars(sala)))
            with self.assertRaises(AttributeError):
                sala.tipo = 'tesoro'
            sala.visitada = True
            self.assertTrue(sala.visitada)

    def test_creacion_por_tipo_y_validaciones(self):
        mazmorra = Mazmorra(11)
        clases = {'pendiente': SalaPendiente, 'descanso': SalaDescanso,
                  'trampa': SalaTrampa, 'tesoro': SalaTesoro,
                  'monstruo': SalaMonstruo, 'salida': SalaSalida}
        for tipo, clase in clases.items():
            self.assertIsInstance(mazmorra.crear_sala(1, tipo, 0 if tipo == 'salida' else 1), clase)
        for num, tipo, dif in ((0, 'trampa', 1), (1, 'inventada', 1),
                               (1, 'trampa', 0), (1, 'salida', 2),
                               (True, 'trampa', 1), (1, 'trampa', True)):
            with self.assertRaises(ValueError):
                mazmorra.crear_sala(num, tipo, dif)

    def test_pendiente_no_aplica_un_evento_por_accidente(self):
        h = Guerrero('A')
        with self.assertRaises(ValueError):
            SalaPendiente(1, 1).aplicar_efecto(h)
        self.assertEqual(h.vida, h.vida_max)

    def test_descanso_recupera_vida_y_mana_sin_superar_maximos(self):
        h = Mago('A')
        h.vida, h.mana = 95, 90
        with patch('main.random.randint', return_value=20):
            self.assertEqual(SalaDescanso(1, 1).aplicar_efecto(h), ('descanso', '', 0))
        self.assertEqual((h.vida, h.mana), (100, 100))

    def test_trampa_aplica_dificultad_y_limita_vida(self):
        h = Guerrero('A')
        h.vida = 7
        with patch('main.random.randint', return_value=10):
            resultado = SalaTrampa(2, 3).aplicar_efecto(h)
        self.assertEqual(resultado, ('trampa', '', 7))
        self.assertEqual(h.vida, 0)

    def test_tesoro_entrega_oro_y_botin(self):
        h = Guerrero('A')
        antes = h.oro
        with patch('main.random.randint', side_effect=[10, 1]):
            self.assertEqual(SalaTesoro(2, 3).aplicar_efecto(h), ('tesoro', '', 0))
        self.assertEqual(h.oro, antes + 30)
        self.assertIsInstance(h.inventario[0], PocionVida)

    def test_monstruo_genera_enemigo_y_delega_al_combate(self):
        h = Guerrero('A')
        enemigo = Gato(2)
        with patch('main.generarMonstruo', return_value=enemigo) as generar:
            with patch('main.iniciarcombate', return_value=('huida', 'El Gato', 8)) as combate:
                resultado = SalaMonstruo(4, 2).aplicar_efecto(h)
        generar.assert_called_once_with(2)
        combate.assert_called_once_with(h, enemigo, None, 4)
        self.assertEqual(resultado, ('huida', 'El Gato', 8))

    def test_elegir_camino_reemplaza_el_objeto_pendiente(self):
        m = Mazmorra(11)
        anterior = m.salas[0]
        with patch.object(Mazmorra, 'elegir_camino', return_value='trampa'):
            with patch('main.random.randint', return_value=5):
                resultado = m.expl_sala(Guerrero('A'))
        self.assertIsInstance(anterior, SalaPendiente)
        self.assertIsInstance(m.salas[0], SalaTrampa)
        self.assertIsNot(m.salas[0], anterior)
        self.assertEqual(m.salas[0].num, 1)
        self.assertTrue(m.salas[0].visitada)
        self.assertEqual(resultado, ('trampa', '', 5))

    def test_salida_completa_sin_pedir_otro_camino(self):
        m = Mazmorra(11)
        m.pos_actual = 10
        with patch.object(Mazmorra, 'elegir_camino') as elegir:
            resultado = m.expl_sala(Guerrero('A'))
        elegir.assert_not_called()
        self.assertEqual(resultado, ('salida', '', 0))
        self.assertTrue(m.completada)
        self.assertIsInstance(m.salas[-1], SalaSalida)
        self.assertEqual(m.expl_sala(Guerrero('A')), ('fin', '', 0))

    def crear_pausa_mixta(self):
        p = Partida(self.carpeta)
        with patch('builtins.input', side_effect=['Aurora', '1']):
            p.crear_personaje()
        p.crear_mazmorra('1')
        with patch.object(Mazmorra, 'elegir_camino', side_effect=['descanso', 'trampa', 'tesoro', 'monstruo']):
            with patch('main.random.randint', side_effect=lambda a, b: a):
                with patch('main.iniciarcombate', return_value=('huida', 'El Gato', 0)):
                    with patch('builtins.input', side_effect=['1', '1', '1', '1', '6']):
                        p.exp_mazmorra()
        return p

    def test_csv_reconstruye_subclases_y_continuar_no_repite_eventos(self):
        p = self.crear_pausa_mixta()
        antes = p.mazmorra.datos_csv(1)
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.mazmorra.datos_csv(1), antes)
        clases = [type(s) for s in otra.mazmorra.salas]
        self.assertEqual(clases[:4], [SalaDescanso, SalaTrampa, SalaTesoro, SalaMonstruo])
        self.assertTrue(all(c is SalaPendiente for c in clases[4:-1]))
        self.assertIs(clases[-1], SalaSalida)
        oro = otra.heroe.oro
        with patch('builtins.input', side_effect=['5', 's']):
            otra.continuar()
        self.assertEqual(otra.heroe.oro, oro)
        self.assertEqual(otra.estadisticas.salas_exp, 4)
        self.assertTrue(otra.guardar())
        self.assertTrue(otra.cargar())
        self.assertEqual(len(otra.exploraciones), 1)
        self.assertEqual(otra.mazmorra.datos_csv(1), antes)

    def test_sala_pendiente_visitada_no_reemplaza_partida_al_cargar(self):
        p = self.crear_pausa_mixta()
        actual = p.heroe
        ruta = Path(self.carpeta, 'salas.csv')
        tabla = pd.read_csv(ruta)
        tabla.loc[0, 'tipo'] = 'pendiente'
        tabla.to_csv(ruta, index=False)
        self.assertFalse(p.cargar())
        self.assertIs(p.heroe, actual)

    def test_reiniciar_crea_nuevas_salas_pendientes(self):
        m = Mazmorra(11)
        anterior = m.salas
        m.reiniciar()
        self.assertIsNot(m.salas[0], anterior[0])
        self.assertTrue(all(isinstance(s, SalaPendiente) for s in m.salas[:-1]))
        self.assertIsInstance(m.salas[-1], SalaSalida)
        self.assertEqual(m.pos_actual, 0)

    def test_trampa_mortal_registra_solo_la_vida_perdida(self):
        p = Partida(self.carpeta)
        with patch('builtins.input', side_effect=['Aurora', '1']):
            p.crear_personaje()
        p.crear_mazmorra('1')
        p.heroe.vida = 3
        with patch.object(Mazmorra, 'elegir_camino', return_value='trampa'):
            with patch('main.random.randint', return_value=10):
                with patch('builtins.input', return_value='1'):
                    p.exp_mazmorra()
        self.assertEqual(p.estadisticas.historial[0]['danio'], 3)
        self.assertEqual(p.estadisticas.a_fila()['max_dano_s'], 3)
        self.assertTrue(p.guardar())
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.estadisticas.historial[0]['danio'], 3)

    def test_fabrica_de_mazmorra_se_utiliza_al_descubrir(self):
        m = Mazmorra(11)
        with patch.object(m, 'crear_sala', wraps=m.crear_sala) as crear:
            with patch.object(Mazmorra, 'elegir_camino', return_value='descanso'):
                m.expl_sala(Guerrero('A'))
        crear.assert_called_once_with(1, 'descanso', 1)
        self.assertIsInstance(m.salas[0], SalaDescanso)
