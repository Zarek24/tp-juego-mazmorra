import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pandas as pd
from pandas.testing import assert_frame_equal
from main import (Evento, Partida, Mazmorra, Guerrero, Mago, Payaso,
                  PocionVida, ElixirFuerza, iniciarcombate)
from soporte_monstruos import MonstruoPrueba


class EventosTest(unittest.TestCase):
    def setUp(self):
        temporal = tempfile.TemporaryDirectory()
        self.addCleanup(temporal.cleanup)
        self.carpeta = temporal.name
        self.salida = io.StringIO()
        captura = contextlib.redirect_stdout(self.salida)
        captura.__enter__()
        self.addCleanup(captura.__exit__, None, None, None)

    def combate(self, heroe, enemigo, entradas, azar=100):
        eventos = []
        opciones = {'side_effect': azar} if isinstance(azar, list) else {'return_value': azar}
        with patch('builtins.input', side_effect=entradas), patch('main.random.randint', **opciones):
            resultado = iniciarcombate(heroe, enemigo, eventos, 1)
        return resultado, [e.a_fila() for e in eventos]

    def test_privacidad_copia_y_validaciones(self):
        e = Evento(1, 1, 'heroe', 'ataque', 100, 10, 5)
        self.assertTrue(all(k.startswith('_Evento__') for k in vars(e)))
        with self.assertRaises(AttributeError):
            e.sala = 4
        fila = e.a_fila()
        fila['danio'] = 999
        self.assertEqual(e.a_fila()['danio'], 5)
        for cambios in ({'sala': 0}, {'turno': -1}, {'danio': -1}, {'mana': True},
                         {'actor': 'otro'}, {'accion': 'otra'}, {'resultado': 'otro'}):
            campos = dict(sala=1, turno=1, actor='heroe', accion='ataque', vida_heroe=100, vida_monstruo=10)
            campos.update(cambios)
            with self.assertRaises(ValueError):
                Evento(**campos)

    def test_ataques_por_turno_y_danio_efectivo(self):
        resultado, eventos = self.combate(Guerrero('A'), MonstruoPrueba(hp=25, ataque=13), ['1', '1'])
        self.assertEqual(resultado, ('victoria', 'Prueba', 3))
        self.assertEqual([(e['turno'], e['actor'], e['accion']) for e in eventos],
                         [(1, 'sistema', 'inicio'), (1, 'heroe', 'ataque'),
                          (1, 'monstruo', 'ataque'), (2, 'heroe', 'ataque'), (2, 'sistema', 'recompensa')])
        self.assertEqual([e['danio'] for e in eventos], [0, 20, 3, 5, 0])

    def test_recompensa_y_curacion_por_subir_de_nivel(self):
        h = Guerrero('A')
        h.vida = 50
        resultado, eventos = self.combate(h, MonstruoPrueba(hp=1, oro=12, exp=100), ['1'])
        self.assertEqual(eventos[1]['danio'], 1)
        self.assertEqual(eventos[-1]['accion'], 'recompensa')
        self.assertEqual(eventos[-1]['curacion'], 120)
        self.assertEqual(eventos[-1]['vida_heroe'], 170)
        self.assertIn('Oro: 12; EXP: 100', eventos[-1]['detalle'])
        self.assertEqual(h.nivel, 2)

    def test_especial_enemiga_y_derrota_limita_danio_a_hp(self):
        h = Guerrero('A')
        h.vida = 1
        resultado, eventos = self.combate(h, Payaso(1), ['1'], 1)
        self.assertEqual(resultado[0], 'derrota')
        self.assertEqual(eventos[-1]['accion'], 'habilidad')
        self.assertEqual((eventos[-1]['danio'], eventos[-1]['vida_heroe']), (1, 0))
        self.assertEqual(eventos[-1]['resultado'], 'derrota')

    def test_magia_sin_mana_se_registra_sin_inventar_danio(self):
        h = Mago('A')
        h.mana = 0
        resultado, eventos = self.combate(h, MonstruoPrueba(), ['2', '4'], [100, 1])
        self.assertEqual(eventos[1]['accion'], 'habilidad')
        self.assertEqual(eventos[1]['resultado'], 'sin_efecto')
        self.assertEqual((eventos[1]['danio'], eventos[1]['mana']), (0, 0))
        self.assertEqual(eventos[-1]['resultado'], 'huida')

    def test_curacion_magica_registra_mana_y_hp(self):
        h = Mago('A')
        h.vida = 50
        _, eventos = self.combate(h, MonstruoPrueba(ataque=11), ['5', '4'], [100, 1])
        e = eventos[1]
        self.assertEqual((e['curacion'], e['vida_heroe'], e['mana']), (30, 80, 0))
        self.assertEqual(h.vida, 74)

    def test_consumible_guarda_nombre_y_curacion_real(self):
        h = Guerrero('A')
        h.vida = 145
        h.inventario.append(PocionVida())
        _, eventos = self.combate(h, MonstruoPrueba(), ['3', '1', '4'], [100, 1])
        self.assertEqual(eventos[1]['detalle'], 'Pocion de vida')
        self.assertEqual(eventos[1]['curacion'], 5)
        self.assertEqual(h.items_usados, 1)

    def test_elixir_se_registra_aunque_no_cure(self):
        h = Guerrero('A')
        h.inventario.append(ElixirFuerza())
        _, eventos = self.combate(h, MonstruoPrueba(), ['3', '1', '4'], [100, 1])
        self.assertEqual(eventos[1]['detalle'], 'Elixir de fuerza')
        self.assertEqual(eventos[1]['curacion'], 0)
        self.assertEqual(h.ataque, 25)

    def test_cancelar_consumible_no_avanza_el_turno(self):
        _, eventos = self.combate(Guerrero('A'), MonstruoPrueba(), ['3', '4'], 1)
        self.assertEqual([e['turno'] for e in eventos], [1, 1, 1])
        self.assertEqual(eventos[1]['resultado'], 'cancelado')
        self.assertTrue(all(e['actor'] != 'monstruo' for e in eventos))

    def test_huida_fallida_registra_respuesta_y_nuevo_turno(self):
        _, eventos = self.combate(Guerrero('A'), MonstruoPrueba(), ['4', '4'], [100, 100, 1])
        huidas = [e for e in eventos if e['accion'] == 'huida']
        self.assertEqual([(e['turno'], e['resultado']) for e in huidas], [(1, 'fallo'), (2, 'huida')])

    def test_entrada_invalida_pierde_turno_y_queda_registrada(self):
        _, eventos = self.combate(Guerrero('A'), MonstruoPrueba(), ['letra', '4'], [100, 1])
        self.assertEqual(eventos[1]['accion'], 'invalida')
        self.assertEqual(eventos[2]['actor'], 'monstruo')
        self.assertEqual(eventos[3]['turno'], 2)

    def pausa_real(self):
        p = Partida(self.carpeta)
        with patch('builtins.input', side_effect=['Aurora', '1']):
            p.crear_personaje()
        p.crear_mazmorra('1')
        with patch.object(Mazmorra, 'elegir_camino', return_value='monstruo'):
            with patch('main.generarMonstruo', return_value=MonstruoPrueba(hp=1, oro=2)):
                with patch('main.random.randint', return_value=100):
                    with patch('builtins.input', side_effect=['1', '1', '6']):
                        p.exp_mazmorra()
        return p

    def test_guardado_carga_y_continuacion_sin_duplicar_eventos(self):
        p = self.pausa_real()
        antes = [e.a_fila() for e in p.eventos]
        self.assertEqual(len(antes), 3)
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual([e.a_fila() for e in otra.eventos], antes)
        with patch('builtins.input', side_effect=['5', 's']):
            otra.continuar()
        self.assertTrue(otra.guardar())
        self.assertTrue(otra.cargar())
        self.assertEqual(len(otra.exploraciones[0]['eventos']), 3)
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            otra.ver_eventos()
        self.assertEqual(salida.getvalue().count('Turno'), 3)
        self.assertEqual([e.a_fila() for e in otra.eventos], antes)

    def test_guardado_anterior_sin_combates_conserva_reportes(self):
        p = self.pausa_real()
        tablas = list(p.tablas_reportes().values())
        Path(self.carpeta, 'combates.csv').unlink()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        self.assertEqual(otra.eventos, ())
        for a, b in zip(tablas, otra.tablas_reportes().values()):
            assert_frame_equal(a, b)
        self.assertEqual(otra.estadisticas.salas_exp, 1)
        self.assertTrue(otra.guardar())

    def test_otra_mazmorra_no_arrastra_el_detalle_actual_anterior(self):
        p = self.pausa_real()
        with patch('builtins.input', side_effect=['5', 's']):
            p.continuar()
        p.crear_mazmorra('2')
        self.assertEqual(p.eventos, ())
        self.assertEqual(len(p.exploraciones[0]['eventos']), 3)
        self.assertTrue(p.guardar())
        self.assertTrue(p.cargar())
        self.assertEqual(p.eventos, ())
        self.assertEqual(len(p.exploraciones[0]['eventos']), 3)

    def test_csv_invalido_no_reemplaza_el_estado_activo(self):
        p = self.pausa_real()
        actual = p.heroe
        antes = [e.a_fila() for e in p.eventos]
        ruta = Path(self.carpeta, 'combates.csv')
        original = pd.read_csv(ruta)
        for campo, valor in [('id_partida', 999), ('sala', 99), ('turno', 0),
                             ('danio', -1), ('actor', 'intruso'), ('orden', 2)]:
            datos = original.copy()
            if isinstance(valor, str):
                datos[campo] = datos[campo].astype(str)
            datos.loc[0, campo] = valor
            datos.to_csv(ruta, index=False)
            self.assertFalse(p.cargar(), campo)
            self.assertIs(p.heroe, actual)
            self.assertEqual([e.a_fila() for e in p.eventos], antes)

    def test_menu_de_historial_sin_partidas(self):
        p = Partida(self.carpeta)
        with patch('builtins.input', side_effect=['11', '3']):
            p.menu()
        self.assertIn('No hay exploraciones con historial', self.salida.getvalue())
        self.assertEqual(list(Path(self.carpeta).iterdir()), [])

    def test_historial_mixto_advierte_turnos_antiguos_no_disponibles(self):
        p = self.pausa_real()
        Path(self.carpeta, 'combates.csv').unlink()
        otra = Partida(self.carpeta)
        self.assertTrue(otra.cargar())
        with patch.object(Mazmorra, 'elegir_camino', return_value='monstruo'):
            with patch('main.generarMonstruo', return_value=MonstruoPrueba(hp=1)):
                with patch('main.random.randint', return_value=100):
                    with patch('builtins.input', side_effect=['1', '1', '6']):
                        otra.continuar()
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            otra.ver_eventos()
        self.assertIn('sin turnos anteriores: [1]', salida.getvalue())
        self.assertEqual({e.sala for e in otra.eventos}, {2})
        self.assertTrue(otra.cargar())
        self.assertEqual({e.sala for e in otra.eventos}, {2})

    def test_dos_combates_reinician_turnos_por_sala_y_se_conservan(self):
        p = self.pausa_real()
        with patch.object(Mazmorra, 'elegir_camino', return_value='monstruo'):
            with patch('main.generarMonstruo', return_value=MonstruoPrueba(hp=1)):
                with patch('main.random.randint', return_value=100):
                    with patch('builtins.input', side_effect=['1', '1', '6']):
                        p.continuar()
        self.assertEqual([(e.sala, e.turno) for e in p.eventos], [(1, 1)] * 3 + [(2, 1)] * 3)
        self.assertTrue(p.cargar())
        self.assertEqual([(e.sala, e.turno) for e in p.eventos], [(1, 1)] * 3 + [(2, 1)] * 3)
