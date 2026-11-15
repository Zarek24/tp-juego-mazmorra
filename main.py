"""Las Criptas de Aurora: juego RPG de consola.

Para seguir una partida: inicio del archivo ejecutable (al final) ->
Partida.menu() -> crear_personaje() -> crear_mazmorra() -> exp_mazmorra().
Las clases de las secciones 1 a 6 son las piezas que utiliza Partida.
"""

import random

vic_clase = {
    "Guerrero": {"jug": 0, "vic": 0},
    "Picaro": {"jug": 0, "vic": 0},
    "Mago": {"jug": 0, "vic": 0}
}


# ============================================================================
# 1. HEROES: base comun y personajes disponibles
# ============================================================================

class Heroe:
    """Datos y comportamiento comunes de todos los personajes jugables."""

    def __init__(self, nombre, rol, vida, ataque, defensa, oro, nivel, exp):
        self.nombre = nombre
        self.__rol = rol
        self.vida_max = vida
        self.vida = vida
        self.ataque = ataque
        self.defensa = defensa
        self.oro = oro
        self.nivel = nivel
        self.exp = exp
        self.__exp_necesaria = 100
        self.__inventario = []
        self.partidas_jugadas = 0
        self.total_salas = 0
        self.total_oro = 0
        self.ultimo_resultado = "Pendiente de explorar"

    # Acceso publico a los datos privados (y validaciones).
    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        valor = valor.strip()
        if not valor:
            raise ValueError("El nombre no puede estar vacio.")
        self.__nombre = valor

    @property
    def rol(self):
        return self.__rol

    @property
    def vida_max(self):
        return self.__vida_max

    @vida_max.setter
    def vida_max(self, valor):
        self.__vida_max = max(1, valor)
        if hasattr(self, "_Heroe__vida"):
            self.vida = self.__vida

    @property
    def vida(self):
        return self.__vida

    @vida.setter
    def vida(self, valor):
        self.__vida = max(0, min(valor, self.vida_max))

    @property
    def ataque(self):
        return self.__ataque

    @ataque.setter
    def ataque(self, valor):
        self.__ataque = max(0, valor)

    @property
    def defensa(self):
        return self.__defensa

    @defensa.setter
    def defensa(self, valor):
        self.__defensa = max(0, valor)

    @property
    def oro(self):
        return self.__oro

    @oro.setter
    def oro(self, valor):
        self.__oro = max(0, valor)

    @property
    def nivel(self):
        return self.__nivel

    @nivel.setter
    def nivel(self, valor):
        self.__nivel = max(1, valor)

    @property
    def exp(self):
        return self.__exp

    @exp.setter
    def exp(self, valor):
        self.__exp = max(0, valor)

    @property
    def inventario(self):
        return self.__inventario

    @property
    def partidas_jugadas(self):
        return self.__partidas_jugadas

    @partidas_jugadas.setter
    def partidas_jugadas(self, valor):
        self.__partidas_jugadas = max(0, valor)

    @property
    def total_salas(self):
        return self.__total_salas

    @total_salas.setter
    def total_salas(self, valor):
        self.__total_salas = max(0, valor)

    @property
    def total_oro(self):
        return self.__total_oro

    @total_oro.setter
    def total_oro(self, valor):
        self.__total_oro = max(0, valor)

    @property
    def ultimo_resultado(self):
        return self.__ultimo_resultado

    @ultimo_resultado.setter
    def ultimo_resultado(self, valor):
        self.__ultimo_resultado = valor

    # Acciones que puede realizar este objeto.
    def ganar_exp(self, pts):
        print(f"{self.nombre} gano {pts} puntos de experiencia.")
        self.exp += pts
        while self.exp >= self.__exp_necesaria:
            self.exp -= self.__exp_necesaria
            self.subir_nivel()

    def subir_nivel(self):
        self.nivel += 1
        self.vida_max += 20
        self.vida = self.vida_max
        self.ataque += 5
        self.defensa += 2
        self.__exp_necesaria += 50
        print(f"\n{self.nombre} subio al nivel {self.nivel}!")
        print(f"Vida maxima: {self.vida_max}")
        print(f"Ataque: {self.ataque}")
        print(f"Defensa: {self.defensa}")
        print(f"Proxima EXP necesaria: {self.__exp_necesaria}")

    def ver_estado(self):
        print("\n--------------- ESTADO DEL HEROE ----------------")
        print(f"|| Nombre: {self.nombre}               ")
        print(f"|| Clase: {self.rol}                   ")
        print(f"|| Vida: {self.vida}/{self.vida_max}    ")
        print(f"|| Ataque: {self.ataque}                    ")
        print(f"|| Defensa: {self.defensa}              ")
        print(f"|| Oro: {self.oro}                       ")
        print(f"|| Nivel: {self.nivel}                  ")
        print(f"|| EXP: {self.exp}                      ")
        print("----------------------------------------------------")

        if self.rol == "Picaro":
            print(f"Probabilidad de critico: {self.critico}%")
        if self.rol == "Mago":
            print(f"Mana: {self.mana}/{self.mana_max}")

        inventario_texto = [item.nombre for item in self.inventario] if self.inventario else "Vacio"
        print(f"Inventario: {inventario_texto}")


class Guerrero(Heroe):
    """Un Heroe con las estadisticas iniciales del guerrero."""

    def __init__(self, nombre):
        super().__init__(nombre, "Guerrero", 150, 20, 10, 10, 1, 0)


class Picaro(Heroe):
    """Un Heroe que puede realizar ataques criticos."""

    def __init__(self, nombre):
        super().__init__(nombre, "Picaro", 100, 10, 10, 100, 1, 0)
        self.critico = 25

    # Acceso publico a los datos privados (y validaciones).
    @property
    def critico(self):
        return self.__critico

    @critico.setter
    def critico(self, valor):
        self.__critico = max(0, min(valor, 100))

    # Acciones que puede realizar este objeto.
    def ataque_critico(self):
        if random.randint(1, 100) <= self.critico:
            return self.ataque * 2
        else:
            return self.ataque


class Mago(Heroe):
    """Un Heroe que utiliza mana para atacar y curarse."""

    def __init__(self, nombre):
        super().__init__(nombre, "Mago", 100, 15, 5, 35, 1, 0)
        self.mana_max = 100
        self.mana = 100

    # Acceso publico a los datos privados (y validaciones).
    @property
    def mana_max(self):
        return self.__mana_max

    @mana_max.setter
    def mana_max(self, valor):
        self.__mana_max = max(0, valor)
        if hasattr(self, "_Mago__mana"):
            self.mana = self.__mana

    @property
    def mana(self):
        return self.__mana

    @mana.setter
    def mana(self, valor):
        self.__mana = max(0, min(valor, self.mana_max))

    # Acciones que puede realizar este objeto.
    def magia(self):
        costo = 40
        if self.mana >= costo:
            self.mana -= costo
            return self.ataque * 2
        else:
            return 0

    def curar(self):
        costo = 100
        curacion = 30
        if self.mana >= costo:
            self.mana -= costo
            self.vida += curacion
            return curacion
        else:
            return 0

    def recuperar_mana(self):
        recuperacion = 20
        self.mana += recuperacion


# ============================================================================
# 2. INVENTARIO: objetos y consumo de pociones
# ============================================================================

class Item:
    """Un objeto del inventario que modifica los atributos de un heroe."""

    def __init__(self, nombre, tipo, valor):
        self.__nombre = nombre
        self.__tipo = tipo
        self.__valor = valor

    # Acceso publico a los datos privados (y validaciones).
    @property
    def nombre(self):
        return self.__nombre

    @property
    def tipo(self):
        return self.__tipo

    @property
    def valor(self):
        return self.__valor

    # Acciones que puede realizar este objeto.
    def aplicar(self, heroe):
        if self.tipo == "pocion":
            heroe.vida += self.valor
            print(f"[{heroe.nombre} uso {self.nombre}: +{self.valor} PV]")
        elif self.tipo == "arma":
            heroe.ataque += self.valor
            print(f"[{heroe.nombre} equipo {self.nombre}: +{self.valor} ATK]")
        elif self.tipo == "armadura":
            heroe.defensa += self.valor
            print(f"[{heroe.nombre} equipo {self.nombre}: +{self.valor} DEF]")


def usar_pocion(heroe):
    pociones = [it for it in heroe.inventario if it.tipo == "pocion"]
    if not pociones:
        print("\nNo tienes pociones en tu mochila.")
        return False
    print(f"\n--- POCIONES EN MOCHILA ({heroe.vida}/{heroe.vida_max} HP) ---")
    for i, it in enumerate(pociones, 1):
        print(f" {i}. {it.nombre} (+{it.valor} HP)")
    print(f" {len(pociones) + 1}. Cancelar")
    opc = input(f"Seleccione una pocion (1-{len(pociones) + 1}): ").strip()
    if opc.isdigit():
        idx = int(opc) - 1
        if 0 <= idx < len(pociones):
            it = pociones[idx]
            heroe.inventario.remove(it)
            it.aplicar(heroe)
            return True
    print("Accion cancelada.")
    return False


# ============================================================================
# 3. REGISTRO DE HEROES
# ============================================================================

class GestionHeroes:
    """Conserva el registro de heroes y permite consultarlos o editarlos."""

    def __init__(self):
        self.__heroes = []

    # Acceso publico a los datos privados (y validaciones).
    @property
    def heroes(self):
        return self.__heroes

    # Acciones que puede realizar este objeto.
    def agregar_heroe(self, heroe):
        self.heroes.append(heroe)

    def listar_heroes(self):
        if len(self.heroes) == 0:
            print("\nNo hay heroes registrados actualmente.")
            return
        print("\n------------- REPORTE E HISTORIAL DE HEROES -------------")
        for i, heroe in enumerate(self.heroes):
            print(f"\nHeroe {i + 1}")
            print(f"Nombre: {heroe.nombre}")
            print(f"Clase: {heroe.rol}")
            print(f"Nivel: {heroe.nivel}")
            print(f"Vida: {max(0, heroe.vida)}/{heroe.vida_max}")
            print(f"Ataque: {heroe.ataque} | Defensa: {heroe.defensa} | Oro actual: {heroe.oro}")
            if heroe.partidas_jugadas > 0:
                print(f"Salas exploradas: {heroe.total_salas}")
                print(f"Oro recolectado: {heroe.total_oro}")
                print(f"Ultimo resultado: {heroe.ultimo_resultado}")
            else:
                print("Estado: Registrado (sin incursiones en mazmorra)")
        print("---------------------------------------------------------")

    def editar_heroe(self, nombre):
        for heroe in self.heroes:
            if heroe.nombre == nombre:
                nuevo_nombre = input("Ingrese el nuevo nombre del heroe: ").strip()
                if nuevo_nombre != "":
                    heroe.nombre = nuevo_nombre
                print("Heroe editado correctamente.")
                return
        print("No se encontro el heroe seleccionado.")

    def eliminar_heroe(self, nombre):
        for heroe in self.heroes:
            if heroe.nombre == nombre:
                self.heroes.remove(heroe)
                print("Heroe eliminado correctamente.")
                return True
        print("No se encontro el heroe.")
        return False


# ============================================================================
# 4. EXPLORACION: salas y mazmorra
# ============================================================================

class Sala:
    """Los datos de una sala individual de la mazmorra."""

    def __init__(self, num, tipo, dif):
        self.__num = num
        self.tipo = tipo
        self.__dif = dif
        self.visitada = False

    # Acceso publico a los datos privados (y validaciones).
    @property
    def num(self):
        return self.__num

    @property
    def tipo(self):
        return self.__tipo

    @tipo.setter
    def tipo(self, valor):
        self.__tipo = valor

    @property
    def dif(self):
        return self.__dif

    @property
    def visitada(self):
        return self.__visitada

    @visitada.setter
    def visitada(self, valor):
        self.__visitada = valor

    # Acciones que puede realizar este objeto.
    def ver_sala(self):
        print()
        print("Numero:", self.num)
        print("Tipo:", self.tipo)
        print("Dificultad:", self.dif)
        if self.visitada:
            print("Visitada: Si")
        else:
            print("Visitada: No")


class Mazmorra:
    """Crea sus salas y resuelve lo que ocurre al explorarlas."""

    def __init__(self, num_salas):
        self.__num_salas = num_salas
        self.__salas = []
        self.pos_actual = 0
        self.completada = False
        self.__rutas = []

        self.crear_rutas()
        self.gen_mazmorra()

    # Acceso publico a los datos privados (y validaciones).
    @property
    def num_salas(self):
        return self.__num_salas

    @property
    def salas(self):
        return self.__salas

    @property
    def pos_actual(self):
        return self.__pos_actual

    @pos_actual.setter
    def pos_actual(self, valor):
        self.__pos_actual = max(0, valor)

    @property
    def completada(self):
        return self.__completada

    @completada.setter
    def completada(self, valor):
        self.__completada = valor

    # Acciones que puede realizar este objeto.
    def crear_rutas(self):
        self.__rutas = [
            {"der": "A la derecha aparece un campo verde...", "izq": "A la izquierda observas...", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"},
            {"der": "A la derecha escuchas agua...", "izq": "A la izquierda encuentras antorchas...", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"},
            {"der": "A la derecha encuentras una puerta...", "izq": "A la izquierda hay un sendero...", "der1": "tesoro", "der2": "monstruo", "izq1": "descanso", "izq2": "trampa"},
            {"der": "A la derecha puedes ver una fogata...", "izq": "A la izquierda escuchas el sonido de monedas...", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"},
            {"der": "A la derecha ves un pequeno cofre...", "izq": "A la izquierda una corriente de aire...", "der1": "tesoro", "der2": "monstruo", "izq1": "descanso", "izq2": "trampa"}
        ]
        while len(self.__rutas) < 20:
             self.__rutas.append({"der": "Camino oscuro.", "izq": "Camino humedo.", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"})

    def gen_mazmorra(self):
        self.__salas = []
        tercio = self.num_salas // 3
        for i in range(1, self.num_salas):
            if i <= tercio:
                dif = 1
            elif i <= tercio * 2:
                dif = 2
            else:
                dif = 3
            nueva_sala = Sala(i, "pendiente", dif)
            self.salas.append(nueva_sala)

        salida = Sala(self.num_salas, "salida", 0)
        self.salas.append(salida)

    def prox_sala(self):
        if self.completada:
            print("\nLa mazmorra ya fue completada.")
            return None
        if self.pos_actual >= len(self.salas):
            print("\nNo existen mas salas.")
            return None

        sala = self.salas[self.pos_actual]
        self.pos_actual += 1
        return sala

    def elegir_camino(self):
        if not self.__rutas:
            self.crear_rutas()

        pos = random.randint(0, len(self.__rutas) - 1)
        escena = self.__rutas.pop(pos)

        print("\nTe encuentras frente a dos caminos.")
        print("Debes decidir por donde continuar.\n")
        print("1. Camino de la derecha")
        print(escena["der"])
        print("\n2. Camino de la izquierda")
        print(escena["izq"])

        while True:
            opcion = input("Que camino eliges? (1-2): ").strip()
            if opcion == "1":
                azar = random.randint(1, 2)
                return escena["der1"] if azar == 1 else escena["der2"]
            elif opcion == "2":
                azar = random.randint(1, 2)
                return escena["izq1"] if azar == 1 else escena["izq2"]
            else:
                print("Opcion invalida. Ingrese 1 o 2.")

    def sala_desc(self, sala, heroe):
        print("\nSala de descanso. El lugar resulta ser seguro y decides descansar.")
        vida_rec = random.randint(10, 20)
        vida_ant = heroe.vida
        heroe.vida += vida_rec
        vida_real = heroe.vida - vida_ant
        print(f"\nRecuperaste {vida_real} puntos de vida.")
        print(f"Vida actual: {heroe.vida}/{heroe.vida_max}")
        if heroe.rol == "Mago":
            heroe.recuperar_mana()
            print(f"Tambien recuperaste mana al descansar: {heroe.mana}/{heroe.mana_max}")

    def sala_trampa(self, sala, heroe):
        print("\nCaiste en una trampa.")
        danio = random.randint(5, 10) * sala.dif
        heroe.vida -= danio
        print(f"\nPierdes {danio} puntos de vida.")
        print(f"Vida actual: {heroe.vida}/{heroe.vida_max}")
        if heroe.vida == 0:
            print("\nEl heroe ha sido derrotado.")
        return danio

    def sala_tesoro(self, sala, heroe):
        print("\nEncontraste un tesoro.")
        oro_gan = random.randint(10, 30) * sala.dif
        heroe.oro += oro_gan
        print(f"\nObtienes {oro_gan} monedas de oro.")
        print(f"Oro actual: {heroe.oro}")
        if random.randint(1, 100) <= 50:
            pocion = Item("Pocion de vida", "pocion", 50)
            heroe.inventario.append(pocion)
            print(f"[BOTIN] Ademas encontraste una '{pocion.nombre}' en el cofre!")

    def sala_monst(self, sala, heroe):
        print("\nAparece un monstruo de las sombras.")
        print(f"\nDificultad del enemigo: {sala.dif}")
        monstruo = generarMonstruo(sala.dif)
        res, nom_m, dano_m = iniciarcombate(heroe, monstruo)
        return res, nom_m, dano_m

    def evento_sala(self, sala, heroe):
        if sala.tipo == "descanso":
            self.sala_desc(sala, heroe)
            return "descanso", "", 0
        elif sala.tipo == "trampa":
            dano_t = self.sala_trampa(sala, heroe)
            return "trampa", "", dano_t
        elif sala.tipo == "tesoro":
            self.sala_tesoro(sala, heroe)
            return "tesoro", "", 0
        elif sala.tipo == "monstruo":
            return self.sala_monst(sala, heroe)

    def expl_sala(self, heroe):
        sala = self.prox_sala()
        if sala is None:
            return "fin", "", 0

        sala.visitada = True
        print(f"\nSala {sala.num} de {self.num_salas}")

        if sala.tipo == "salida":
            print("\nDespues de un largo recorrido, observas una enorme puerta iluminada.")
            print("Mazmorra completada.")
            self.completada = True
            return "salida", "", 0

        print(f"\nDificultad de la zona: {sala.dif}")
        tipo = self.elegir_camino()
        sala.tipo = tipo
        print("\nHas elegido continuar por ese camino.")
        return self.evento_sala(sala, heroe)


# ============================================================================
# 5. COMBATE: generacion de enemigos y turnos
# ============================================================================

def generarMonstruo(nivel_mazmorra):
    monstruos = {
        "monstruo1" : {"nombre": "El Gato", "hp": 15, "ataque": 7, "defensa": 50, "oro": 5, "exp": 20},
        "monstruo2" : {"nombre": "Payaso", "hp": 25, "ataque": 25, "defensa": 30, "oro": 80, "exp": 10},
        "monstruo3" : {"nombre": "Zombies", "hp": 30, "ataque": 15, "defensa": 5, "oro": 20, "exp": 5},
        "monstruo4" : {"nombre": "Leviatan", "hp": 100, "ataque": 50, "defensa": 10, "oro": 100, "exp": 50},
    }
    monstruoBase = random.choice(list(monstruos.values()))
    monstruo = monstruoBase.copy()
    monstruo["hp"] += int(nivel_mazmorra * 10)
    monstruo["ataque"] += int(nivel_mazmorra * 3)
    monstruo["defensa"] += int(nivel_mazmorra * 1.5)
    monstruo["oro"] += int(nivel_mazmorra * 1.5)
    monstruo["exp"] += int(nivel_mazmorra * 1.5)
    return monstruo


def iniciarcombate(heroe, monstruo):
    print(f"COMBATE INICIADO! {heroe.nombre} VS {monstruo['nombre']} ({monstruo['hp']} HP)")
    dano_rec = 0

    while (heroe.vida > 0 and monstruo["hp"] > 0):
        print(f"\n--- Tu turno ({heroe.vida}/{heroe.vida_max} HP) ---")
        print("1. Atacar")
        if heroe.rol == "Mago":
            print(f"Mana: {heroe.mana}/{heroe.mana_max}")
            print("2. Lanzar Magia (40 Mana - Doble danio)")
            print("3. Curacion Magica (100 Mana - +30 HP)")
            opc_pocion, opc_huir = "4", "5"
        else:
            opc_pocion, opc_huir = "2", "3"
        print(f"{opc_pocion}. Usar pocion")
        print(f"{opc_huir}. Intentar huir")
        opcion = input(f"Elige una accion (1-{opc_huir}): ").strip()

        if opcion == "1":
            danio_base = heroe.ataque
            if heroe.rol == "Picaro":
                danio_base = heroe.ataque_critico()
                if danio_base > heroe.ataque:
                    print("[CRITICO] Golpe critico del Picaro!")
            danio = max(5, danio_base - monstruo["defensa"])
            monstruo["hp"] -= danio
            print(f"Atacas a {monstruo['nombre']} e infliges {danio} de danio. (HP Monstruo: {max(0, monstruo['hp'])})")
        elif opcion == opc_pocion:
            if not usar_pocion(heroe):
                continue
        elif opcion == opc_huir:
            if random.randint(1, 100) <= 20:
                print("Lograste huir del combate exitosamente.")
                return "huida", monstruo["nombre"], dano_rec
            print("NO LOGRASTE HUIR DEL COMBATE!!")
        elif heroe.rol == "Mago" and opcion == "2":
            dano_magico = heroe.magia()
            if dano_magico:
                danio = max(10, dano_magico - monstruo["defensa"] // 2)
                monstruo["hp"] -= danio
                print(f"[MAGIA] Infliges {danio} de danio. (Mana: {heroe.mana}/{heroe.mana_max})")
            else:
                print("No tienes suficiente mana. Pierdes turno.")
        elif heroe.rol == "Mago" and opcion == "3":
            if heroe.curar():
                print(f"[MAGIA] Te has curado. (HP: {heroe.vida}/{heroe.vida_max})")
            else:
                print("No tienes suficiente mana. Pierdes turno.")
        else:
            print("Dato incorrecto. Pierdes turno")

        if monstruo["hp"] <= 0:
            print(f"\nHas derrotado a {monstruo['nombre']}!")
            heroe.oro += int(monstruo["oro"])
            heroe.ganar_exp(int(monstruo["exp"]))
            print(f"Recompensas obtenidas: +{int(monstruo['oro'])} de oro, +{int(monstruo['exp'])} de experiencia.")
            if heroe.rol == "Mago":
                heroe.recuperar_mana()
                print(f"[MANA] Recuperas 20 de mana tras la batalla. (Mana: {heroe.mana}/{heroe.mana_max})")
            if random.randint(1, 100) <= 35:
                botin = Item("Pocion de vida", "pocion", 50)
                heroe.inventario.append(botin)
                print(f"[BOTIN] {monstruo['nombre']} dejo caer una '{botin.nombre}'!")
            return "victoria", monstruo["nombre"], dano_rec

        print(f"\n--- Turno del monstruo {monstruo['nombre']} ---")
        danio_monstruo = max(1, monstruo["ataque"] - heroe.defensa)
        heroe.vida -= danio_monstruo
        dano_rec += danio_monstruo

        print(f"{monstruo['nombre']} te ha atacado y te infligio {danio_monstruo} de danio. (Tu HP: {max(0, heroe.vida)})(Tu defensa: {max(0, heroe.defensa)})")
        if heroe.vida <= 0:
            print(f"\n{heroe.nombre} ha caido en combate por {monstruo['nombre']}... DERROTA!")
            return "derrota", monstruo["nombre"], dano_rec


# ============================================================================
# 6. ESTADISTICAS DE UNA EXPLORACION
# ============================================================================

class Est_Partida():
    """Acumula los resultados de una exploracion y muestra su reporte."""

    def __init__(self):
        self.salas_exp = 0
        self.oro_total = 0
        self.__max_dano_s = 0
        self.__sala_max_dano = 0
        self.__max_tesoro = 0
        self.__monst_dificil = ""
        self.__max_dano_m = 0
        self.items_uso = 0

    # Acceso publico a los datos privados (y validaciones).
    @property
    def salas_exp(self):
        return self.__salas_exp

    @salas_exp.setter
    def salas_exp(self, valor):
        self.__salas_exp = max(0, valor)

    @property
    def oro_total(self):
        return self.__oro_total

    @oro_total.setter
    def oro_total(self, valor):
        self.__oro_total = max(0, valor)

    @property
    def items_uso(self):
        return self.__items_uso

    @items_uso.setter
    def items_uso(self, valor):
        self.__items_uso = max(0, valor)

    # Acciones que puede realizar este objeto.
    def add_dano_s(self, danio, num_sala=0):
        if danio > self.__max_dano_s:
            self.__max_dano_s = danio
            self.__sala_max_dano = num_sala

    def add_monst(self, nombre, danio):
        if danio > self.__max_dano_m:
            self.__max_dano_m = danio
            self.__monst_dificil = nombre

    def add_tesoro(self, oro):
        self.oro_total = self.oro_total + oro
        if oro > self.__max_tesoro:
            self.__max_tesoro = oro

    def calc_report(self, heroe):
        print("\n--- REPORTE FINAL DE EXPLORACION ---")
        print(f"Heroe: {heroe.nombre} (Nivel {heroe.nivel})")
        print(f"Salas exploradas: {self.salas_exp}")
        print(f"Oro total recolectado: {self.oro_total}")
        print(f"Tesoro mas valioso: {self.__max_tesoro} de oro")
        if self.__sala_max_dano > 0:
            print(f"Mayor danio sufrido en sala: {self.__max_dano_s} pts (Sala {self.__sala_max_dano})")
        else:
            print(f"Mayor danio sufrido en sala: {self.__max_dano_s}")
        if self.__monst_dificil:
            print(f"Monstruo mas dificil: {self.__monst_dificil} ({self.__max_dano_m} pts danio)")
        print(f"Items consumidos: {self.items_uso}")

        # Metricas
        jugados = vic_clase[heroe.rol]["jug"]
        victorias = vic_clase[heroe.rol]["vic"]
        porcentaje = (victorias / jugados * 100) if jugados > 0 else 0
        print(f"Porcentaje de victorias ({heroe.rol}): {porcentaje:.2f}%")
        print("------------------------------------")


# ============================================================================
# 7. PARTIDA: menus y coordinacion del juego
# ============================================================================

class Partida:
    """Coordina los menus y los objetos del juego; no es un personaje."""

    def __init__(self):
        # Se crearan despues de que el jugador elija personaje y dificultad.
        self.__heroe = None
        self.__mazmorra = None
        self.__dificultad = ""

        # Estos objetos si se crean ahora, al construir la Partida.
        self.__estadisticas = Est_Partida()
        self.__gestor = GestionHeroes()

    # Acceso publico a los datos privados (y validaciones).
    @property
    def heroe(self):
        return self.__heroe

    @property
    def mazmorra(self):
        return self.__mazmorra

    @property
    def estadisticas(self):
        return self.__estadisticas

    @property
    def gestor(self):
        return self.__gestor

    # Acciones que puede realizar este objeto.
    def menu(self):
        while True:
            print("\n==============================================")
            print("||          Las criptas de Aurora             ||")
            print("================================================")
            print("1. Jugar")
            print("2. Reportes de heroes (Historial)")
            print("3. Salir")
            opcion = input("Ingrese una opcion (1-3): ").strip()

            if opcion == "1":
                self.crear_personaje()

                print("\nElija su dificultad:")
                print("1. Facil (11 salas)")
                print("2. Normal (15 salas)")
                print("3. Dificil (20 salas)")
                dif = input("Ingrese la dificultad (1-3): ").strip()
                self.crear_mazmorra(dif)

                while True:
                    if self.heroe not in self.gestor.heroes:
                        break

                    print("\n--- PREPARACION ANTES DE ENTRAR ---")
                    print("1. Ir a la Tienda (comprar items)")
                    print("2. Ver inventario")
                    print("3. Entrar a la mazmorra (Comenzar exploracion)")
                    print("4. Editar nombre del heroe")
                    print("5. Eliminar heroe y volver")
                    print("6. Volver al menu principal")
                    sub_opc = input("Seleccione una opcion (1-6): ").strip()

                    if sub_opc == "1":
                        self.tienda()
                    elif sub_opc == "2":
                        self.ver_inventario()
                    elif sub_opc == "3":
                        print("\n[!] Entrando a las profundidades de la mazmorra!")
                        self.exp_mazmorra()
                        if self.heroe.vida <= 0 or self.mazmorra.completada:
                            break
                        print(f"\nRegresas a salvo a la villa con {self.heroe.oro} monedas de oro.")
                        self.crear_mazmorra(self.__dificultad)
                    elif sub_opc == "4":
                        self.gestor.editar_heroe(self.heroe.nombre)
                    elif sub_opc == "5":
                        exito = self.gestor.eliminar_heroe(self.heroe.nombre)
                        if exito:
                            break
                    elif sub_opc == "6":
                        break
                    else:
                        print("Opcion invalida.")

            elif opcion == "2":
                self.gestor.listar_heroes()

            elif opcion == "3":
                print("\nSaliendo del juego...")
                break
            else:
                print("Opcion invalida, intente de nuevo.")

    def crear_personaje(self):
        """Pide la eleccion, construye un personaje y guarda su referencia."""
        print("\n--- CREACION DEL HEROE ---")
        nombre = input("Ingresa el nombre de tu heroe: ").strip()
        while not nombre:
            nombre = input("El nombre no puede estar vacio: ").strip()

        print("\nElige tu clase:")
        print("1. Guerrero")
        print("2. Picaro")
        print("3. Mago")
        rol = input("Ingrese una opcion (1-3): ").strip()

        # Cada constructor llama a Heroe.__init__ mediante super().
        if rol == "1":
            self.__heroe = Guerrero(nombre)
        elif rol == "2":
            self.__heroe = Picaro(nombre)
        elif rol == "3":
            self.__heroe = Mago(nombre)
        else:
            print("Opcion invalida, se asigna Guerrero por defecto.")
            self.__heroe = Guerrero(nombre)

        self.gestor.agregar_heroe(self.heroe)

        print(f"\nHeroe '{self.heroe.nombre}' creado con exito como {self.heroe.rol}!")
        print(f"Oro disponible: {self.heroe.oro} monedas.")
        self.heroe.ver_estado()

    def crear_mazmorra(self, dificultad):
        """Construye una Mazmorra; su constructor crea las salas."""
        print("\nCreando mazmorra...")
        self.__dificultad = dificultad
        if dificultad == "1":
            num_salas = 11
        elif dificultad == "2":
            num_salas = 15
        elif dificultad == "3":
            num_salas = 20
        else:
            num_salas = 11

        self.__mazmorra = Mazmorra(num_salas)
        print(f"Mazmorra generada con {num_salas} salas.")

    def tienda(self):
        # Equipamiento adaptado por clase
        if self.heroe.rol == "Mago":
            nombre_arma = "Baculo Magico"
            nombre_armadura = "Tunica Encantada"
        elif self.heroe.rol == "Picaro":
            nombre_arma = "Daga Afilada"
            nombre_armadura = "Escudo de Cuero"
        else:
            nombre_arma = "Espada Corta"
            nombre_armadura = "Escudo de Madera"

        while True:
            print("\n--- TIENDA DE LA VILLA ---")
            print(f"Oro de {self.heroe.nombre} ({self.heroe.rol}): {self.heroe.oro} monedas")
            print("1. Pocion de vida (+50 HP) - 10 monedas")
            print(f"2. {nombre_arma} (+5 ATK) - 20 monedas")
            print(f"3. {nombre_armadura} (+5 DEF) - 20 monedas")
            print("4. Salir de la tienda")
            opcion = input("Ingrese una opcion (1-4): ").strip()

            if opcion == "4":
                print("Gracias por tu visita a la tienda.")
                break
            if opcion == "1":
                item = Item("Pocion de vida", "pocion", 50)
                precio = 10
            elif opcion == "2":
                item = Item(nombre_arma, "arma", 5)
                precio = 20
            elif opcion == "3":
                item = Item(nombre_armadura, "armadura", 5)
                precio = 20
            else:
                print("Opcion invalida, intente de nuevo.")
                continue

            if self.heroe.oro < precio:
                print("No tienes suficiente oro.")
                continue
            self.heroe.oro -= precio
            self.heroe.inventario.append(item)
            if item.tipo != "pocion":
                item.aplicar(self.heroe)
            print(f"Compraste {item.nombre}!")

    def ver_inventario(self):
        print(f"\n--- INVENTARIO DE {self.heroe.nombre.upper()} ---")
        if not self.heroe.inventario:
            print("Tu mochila esta vacia.")
        else:
            for i, it in enumerate(self.heroe.inventario, 1):
                print(f" {i}. {it.nombre} ({it.tipo} - Valor: +{it.valor})")

    def usar_item(self):
        if usar_pocion(self.heroe):
            self.estadisticas.items_uso += 1

    def exp_mazmorra(self):
        print("\n==============================================")
        print("||   INICIANDO EXPLORACION DE LA MAZMORRA! ||")
        print("==============================================")

        self.__estadisticas = Est_Partida()
        oro_inicial = self.heroe.oro
        res = "retirado"

        while not self.mazmorra.completada and self.heroe.vida > 0:
            print(f"\n--- ESTADO: {self.heroe.nombre} ({self.heroe.vida}/{self.heroe.vida_max} HP) | Oro: {self.heroe.oro} ---")
            print("1. Avanzar a la siguiente sala")
            print("2. Ver estado del heroe")
            print("3. Ver inventario")
            print("4. Usar pocion / item")
            print("5. Retirarse de la mazmorra")
            opc = input("Seleccione una opcion (1-5): ").strip()

            if opc == "1":
                vida_antes = self.heroe.vida
                oro_antes = self.heroe.oro

                res, nom_m, dano_m = self.mazmorra.expl_sala(self.heroe)
                self.estadisticas.salas_exp += 1

                if res in ["victoria", "derrota", "huida"]:
                    vic_clase[self.heroe.rol]["jug"] += 1
                    if res == "victoria":
                        vic_clase[self.heroe.rol]["vic"] += 1

                danio_sala = max(0, vida_antes - self.heroe.vida)
                if danio_sala > 0:
                    self.estadisticas.add_dano_s(danio_sala, self.mazmorra.pos_actual)

                if nom_m != "":
                    self.estadisticas.add_monst(nom_m, dano_m)

                oro_ganado = max(0, self.heroe.oro - oro_antes)
                if oro_ganado > 0:
                    self.estadisticas.add_tesoro(oro_ganado)

                if res == "derrota" or self.heroe.vida <= 0:
                    print(f"\n[DERROTA] {self.heroe.nombre} ha caido... Fin de la exploracion.")
                    break
                elif res == "huida":
                    print("\nLograste huir del combate y te mantienes alerta.")
                elif res == "salida":
                    print(f"\n[VICTORIA] Felicidades! {self.heroe.nombre} ha completado la mazmorra.")
                    break

            elif opc == "2":
                self.heroe.ver_estado()
            elif opc == "3":
                self.ver_inventario()
            elif opc == "4":
                self.usar_item()
            elif opc == "5":
                confirm = input("Seguro que deseas retirarte? (s/n): ").strip().lower()
                if confirm == "s":
                    print("\nDecides retirarte de la mazmorra con vida.")
                    res = "retirado"
                    break
            else:
                print("Opcion invalida.")

        self.estadisticas.oro_total = max(0, self.heroe.oro - oro_inicial)
        self.estadisticas.calc_report(self.heroe)

        # Actualizar reporte historico del heroe
        self.heroe.partidas_jugadas += 1
        self.heroe.total_salas += self.estadisticas.salas_exp
        self.heroe.total_oro += self.estadisticas.oro_total
        if res == "salida":
            self.heroe.ultimo_resultado = "Victoria (Mazmorra superada)"
        elif res == "derrota" or self.heroe.vida <= 0:
            self.heroe.ultimo_resultado = "Derrotado en combate"
        else:
            self.heroe.ultimo_resultado = "Retirado con vida"


# INICIO: se crea el controlador y se abre el menu.
if __name__ == "__main__":
    juego = Partida()
    juego.menu()
