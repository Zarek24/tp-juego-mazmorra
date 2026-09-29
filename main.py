import random

# ==============================================================================
# MODULO 2: CLASES DEL HEROE (Integrante 2)
# ==============================================================================
# TODO: Crear la clase Heroe.
# Atributos sugeridos: nombre, clase (Guerrero, Picaro, Mago), vida_max, vida,
#                      ataque, defensa, oro, nivel, exp.
# Metodos a programar:
#   - ver_estado(self): muestra las estadisticas del heroe.
#   - ganar_exp(self, pts): suma exp y llama a subir_nivel si corresponde.
#   - subir_nivel(self): aumenta nivel y atributos.


# ==============================================================================
# MODULO 3: CLASES DE MAZMORRA Y SALAS (Integrante 3)
# ==============================================================================
# TODO: Crear la clase Sala y la clase Mazmorra.
# Sala:
#   - Atributos: num, tipo (monstruo, tesoro, trampa, descanso, salida), dif, visitada.
# Mazmorra:
#   - Atributos: lista de salas (minimo 10 salas).
#   - Metodos: gen_mazmorra(self), prox_sala(self).


# ==============================================================================
# MODULO 4: MONSTRUOS Y COMBATE (Integrante 4)
# ==============================================================================
# TODO: Crear la clase Monstruo y la clase Combate.
# Monstruo:
#   - Atributos: dif, vida, ataque.
#   - Metodos: atacar(self, heroe).
# Combate:
#   - Metodos: ejecutar(self) -> ciclo por turnos hasta que muera el heroe o monstruo.


# ==============================================================================
# MODULO 5: ITEMS Y REPORTES (Integrante 5)
# ==============================================================================
# TODO: Crear la clase Item y la logica de reportes.
# Item:
#   - Atributos: nombre, tipo, valor.
#   - Metodos: aplicar(self, heroe).
# Reportes:
#   - Mostrar salas recorridas, oro acumulado y resumen de partida.


# ==============================================================================
# MODULO 1: CONTROLADOR PRINCIPAL Y MENU (Integrante 1 - Tu parte)
# ==============================================================================
# Aqui programas tu menu interactivo con un bucle while que conecte todo.
