import random

# ==============================================================================
# ESTRUCTURAS GLOBALES EN MEMORIA (TP)
# ==============================================================================
heroe = {}
mazmorra = []
items = []


# ==============================================================================
# MODULO 2: GESTION DEL HEROE (Integrante 2)
# ==============================================================================
def reg_heroe():
    # Registra nombre, clase (Guerrero, Picaro, Mago) y estadisticas base
    pass


def ver_heroe():
    # Muestra los datos actuales del heroe en pantalla
    pass


def subir_nivel():
    # Gestiona el incremento de nivel y atributos segun experiencia
    pass


# ==============================================================================
# MODULO 3: MAZMORRA Y SALAS (Integrante 3)
# ==============================================================================
def gen_mazmorra():
    # Genera proceduralmente minimo 10 salas con salida final
    pass


def expl_sala():
    # Gestiona el avance por la mazmorra y activa eventos de sala
    pass


def tratar_trampa():
    # Resuelve el danio y efectos al caer en una trampa
    pass


def tratar_desc():
    # Aplica curacion y descanso en la sala correspondiente
    pass


# ==============================================================================
# MODULO 4: COMBATE POR TURNOS (Integrante 4)
# ==============================================================================
def iniciar_comb():
    # Inicia el enfrentamiento por turnos contra un monstruo
    pass


def turno_heroe():
    # Ejecuta la accion de ataque o habilidad del jugador
    pass


def turno_mon():
    # Calcula el contraataque y danio recibido del monstruo
    pass


def calc_danio():
    # Calcula el danio neto aplicando formulas de ataque y defensa
    pass


# ==============================================================================
# MODULO 5: INVENTARIO Y REPORTES (Integrante 5)
# ==============================================================================
def ver_items():
    # Lista las pociones, armas y armaduras del inventario
    pass


def usar_item():
    # Aplica el efecto de una pocion o equipamiento
    pass


def agregar_item():
    # Inserta un nuevo objeto encontrado en el inventario
    pass


def gen_reportes():
    # Calcula y muestra las estadisticas y metricas solicitadas
    pass


# ==============================================================================
# MODULO 1: MENU PRINCIPAL E INTEGRACION (Integrante 1)
# ==============================================================================
def menu_principal():
    while True:
        print("\n===============================")
        print("    LAS CRIPTAS DE NOSE     ")
        print("===============================")
        print("1. Registrar heroe")
        print("2. Ver estado del heroe")
        print("3. Generar mazmorra")
        print("4. Explorar siguiente sala")
        print("5. Ver inventario")
        print("6. Usar item")
        print("7. Ver reportes")
        print("8. Salir")
        print("===============================")
        opc = input("Seleccione una opcion (1-8): ").strip()

        if opc == "1":
            reg_heroe()
        elif opc == "2":
            ver_heroe()
        elif opc == "3":
            gen_mazmorra()
        elif opc == "4":
            expl_sala()
        elif opc == "5":
            ver_items()
        elif opc == "6":
            usar_item()
        elif opc == "7":
            gen_reportes()
        elif opc == "8":
            print("\nGracias por jugar. Fin de la partida.")
            break
        else:
            print("\nOpcion no valida. Intente de nuevo.")


# Ejecucion directa del programa
menu_principal()
