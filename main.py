import random

vic_clase = {
    "Guerrero": {"jug": 0, "vic": 0},
    "Picaro": {"jug": 0, "vic": 0},
    "Mago": {"jug": 0, "vic": 0}
}

# ==============================================================================
# MODULO 2: CLASES DEL HEROE
# ==============================================================================

class Heroe:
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
        self.exp_necesaria = 100
        self.__inventario = []
        self.partidas_jugadas = 0
        self.total_salas = 0
        self.total_oro = 0
        self.ultimo_resultado = "Pendiente de explorar"

    def ganar_exp(self, pts):
        print(f"{self.nombre} gano {pts} puntos de experiencia.")
        self.exp += pts
        while self.exp >= self.exp_necesaria:
            self.exp -= self.exp_necesaria
            self.subir_nivel()

    def subir_nivel(self):
        self.nivel += 1
        self.vida_max += 20
        self.vida = self.vida_max
        self.ataque += 5
        self.defensa += 2
        self.exp_necesaria += 50
        print(f"\n{self.nombre} subio al nivel {self.nivel}!")
        print(f"Vida maxima: {self.vida_max}")
        print(f"Ataque: {self.ataque}")
        print(f"Defensa: {self.defensa}")
        print(f"Proxima EXP necesaria: {self.exp_necesaria}")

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

    # Propiedades publicas: acceso controlado a los atributos privados.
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
    def exp_necesaria(self):
        return self.__exp_necesaria

    @exp_necesaria.setter
    def exp_necesaria(self, valor):
        self.__exp_necesaria = max(1, valor)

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


class Guerrero(Heroe):
    def __init__(self, nombre):
        super().__init__(nombre, "Guerrero", 150, 20, 10, 10, 1, 0)

class Picaro(Heroe):
    def __init__(self, nombre):
        super().__init__(nombre, "Picaro", 100, 10, 10, 100, 1, 0)
        self.critico = 25

    def ataque_critico(self):
        if random.randint(1, 100) <= self.critico:
            return self.ataque * 2
        else:
            return self.ataque

    # Propiedades publicas: acceso controlado a los atributos privados.
    @property
    def critico(self):
        return self.__critico

    @critico.setter
    def critico(self, valor):
        self.__critico = max(0, min(valor, 100))


class Mago(Heroe):
    def __init__(self, nombre):
        super().__init__(nombre, "Mago", 100, 15, 5, 35, 1, 0)
        self.mana_max = 100
        self.mana = 100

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
            if self.vida > self.vida_max:
                self.vida = self.vida_max
            return curacion
        else:
            return 0

    def recuperar_mana(self):
        recuperacion = 20
        self.mana += recuperacion
        if self.mana > self.mana_max:
            self.mana = self.mana_max

    # Propiedades publicas: acceso controlado a los atributos privados.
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


class GestionHeroes:
    def __init__(self):
        self.__heroes = []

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
                nuevo_nombre = input("Ingrese el nuevo nombre del heroe: ")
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

    # Propiedades publicas: acceso controlado a los atributos privados.
    @property
    def heroes(self):
        return self.__heroes



# ==============================================================================
# MODULO 3: CLASES DE MAZMORRA Y SALAS
# ==============================================================================

class Sala:
    def __init__(self, num, tipo, dif):
        self.__num = num
        self.tipo = tipo
        self.__dif = dif
        self.visitada = False

    def ver_sala(self):
        print()
        print("Numero:", self.num)
        print("Tipo:", self.tipo)
        print("Dificultad:", self.dif)
        if self.visitada:
            print("Visitada: Si")
        else:
            print("Visitada: No")

    # Propiedades publicas: acceso controlado a los atributos privados.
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


class Mazmorra:
    def __init__(self, num_salas):
        self.__num_salas = num_salas
        self.__salas = []
        self.pos_actual = 0
        self.completada = False
        self.__rutas = []

        self.crear_rutas()
        self.gen_mazmorra()

    def crear_rutas(self):
        self.__rutas = [
            {"der": "A la derecha aparece un campo verde...", "izq": "A la izquierda observas...", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"},
            {"der": "A la derecha escuchas agua...", "izq": "A la izquierda encuentras antorchas...", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"},
            {"der": "A la derecha encuentras una puerta...", "izq": "A la izquierda hay un sendero...", "der1": "tesoro", "der2": "monstruo", "izq1": "descanso", "izq2": "trampa"},
            {"der": "A la derecha puedes ver una fogata...", "izq": "A la izquierda escuchas el sonido de monedas...", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"},
            {"der": "A la derecha ves un pequeno cofre...", "izq": "A la izquierda una corriente de aire...", "der1": "tesoro", "der2": "monstruo", "izq1": "descanso", "izq2": "trampa"}
        ]
        while len(self.rutas) < 20:
             self.rutas.append({"der": "Camino oscuro.", "izq": "Camino humedo.", "der1": "descanso", "der2": "trampa", "izq1": "tesoro", "izq2": "monstruo"})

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
        if not self.rutas:
            self.crear_rutas()

        pos = random.randint(0, len(self.rutas) - 1)
        escena = self.rutas.pop(pos)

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
        if heroe.vida > heroe.vida_max:
            heroe.vida = heroe.vida_max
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
        if heroe.vida < 0:
            heroe.vida = 0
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

    # Propiedades publicas: acceso controlado a los atributos privados.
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

    @property
    def rutas(self):
        return self.__rutas



# ==============================================================================
# MODULO 4: MONSTRUOS Y COMBATE
# ==============================================================================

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

def usar_pocion_combate(heroe):
    pociones = [it for it in heroe.inventario if it.tipo == "pocion"]
    if not pociones:
        print("\nNo tienes pociones en tu mochila para usar en combate.")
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

def iniciarcombate(Heroe, monstruo):
    print(f"COMBATE INICIADO! {Heroe.nombre} VS {monstruo['nombre']} ({monstruo['hp']} HP)")
    dano_rec = 0

    while (Heroe.vida > 0 and monstruo["hp"] > 0):
        if Heroe.rol == "Mago":
            print(f"\n--- Tu turno ({Heroe.vida}/{Heroe.vida_max} HP) | Mana: {Heroe.mana}/{Heroe.mana_max} ---")
            print("1. Atacar")
            print("2. Lanzar Magia (40 Mana - Doble danio)")
            print("3. Curacion Magica (100 Mana - +30 HP)")
            print("4. Usar pocion")
            print("5. Intentar huir")
            opcion = input("Elige una accion (1-5): ").strip()

            if opcion == "1":
                danioHeroe = max(5, Heroe.ataque - monstruo["defensa"])
                monstruo["hp"] -= danioHeroe
                print(f"Atacas a {monstruo['nombre']} y le infliges {danioHeroe} de danio. (HP Monstruo: {max(0, monstruo['hp'])}) (Defensa Monstruo: {max(0, monstruo['defensa'])})")
            elif opcion == "2":
                if Heroe.mana >= 40:
                    dano_magico = Heroe.magia()
                    danioHeroe = max(10, dano_magico - (monstruo["defensa"] // 2))
                    monstruo["hp"] -= danioHeroe
                    print(f"[MAGIA] Lanzas un hechizo devastador a {monstruo['nombre']} e infliges {danioHeroe} de danio! (HP Monstruo: {max(0, monstruo['hp'])}) (Mana restante: {Heroe.mana}/{Heroe.mana_max})")
                else:
                    print(f"No tienes suficiente mana ({Heroe.mana}/40). Pierdes turno.")
            elif opcion == "3":
                if Heroe.mana >= 100:
                    Heroe.curar()
                    print(f"[MAGIA] Te has curado con tu magia. (HP: {Heroe.vida}/{Heroe.vida_max}) (Mana restante: {Heroe.mana}/{Heroe.mana_max})")
                else:
                    print(f"No tienes suficiente mana ({Heroe.mana}/100). Pierdes turno.")
            elif opcion == "4":
                usado = usar_pocion_combate(Heroe)
                if not usado:
                    continue
            elif opcion == "5":
                if (random.randint(1, 100) <= 20):
                    print("Lograste huir del combate exitosamente.")
                    return "huida", monstruo["nombre"], dano_rec
                else:
                    print("\nNO LOGRASTE HUIR DEL COMBATE!!")
            else:
                print("Dato incorrecto. Pierdes turno")

        else:
            print(f"\n--- Tu turno ({Heroe.vida}/{Heroe.vida_max} HP) ---")
            print("1. Atacar")
            print("2. Usar pocion")
            print("3. Intentar huir")
            opcion = input("Elige una accion (1-3): ").strip()

            if opcion == "1":
                if Heroe.rol == "Picaro":
                    danio_base = Heroe.ataque_critico()
                    if danio_base > Heroe.ataque:
                        print("[CRITICO] Golpe critico del Picaro!")
                else:
                    danio_base = Heroe.ataque
                danioHeroe = max(5, danio_base - monstruo["defensa"])
                monstruo["hp"] -= danioHeroe
                print(f"Atacas a {monstruo['nombre']} y le infliges {danioHeroe} de danio. (HP Monstruo: {max(0, monstruo['hp'])}) (Defensa Monstruo: {max(0, monstruo['defensa'])})")
            elif opcion == "2":
                usado = usar_pocion_combate(Heroe)
                if not usado:
                    continue
            elif opcion == "3":
                if (random.randint(1, 100) <= 20):
                    print("Lograste huir del combate exitosamente.")
                    return "huida", monstruo["nombre"], dano_rec
                else:
                    print("\nNO LOGRASTE HUIR DEL COMBATE!!")
            else:
                print("Dato incorrecto. Pierdes turno")

        if monstruo["hp"] <= 0:
            print(f"\nHas derrotado a {monstruo['nombre']}!")
            Heroe.oro += int(monstruo["oro"])
            Heroe.ganar_exp(int(monstruo["exp"]))
            print(f"Recompensas obtenidas: +{int(monstruo['oro'])} de oro, +{int(monstruo['exp'])} de experiencia.")
            if Heroe.rol == "Mago":
                Heroe.recuperar_mana()
                print(f"[MANA] Recuperas 20 de mana tras la batalla. (Mana: {Heroe.mana}/{Heroe.mana_max})")
            if random.randint(1, 100) <= 35:
                botin = Item("Pocion de vida", "pocion", 50)
                Heroe.inventario.append(botin)
                print(f"[BOTIN] {monstruo['nombre']} dejo caer una '{botin.nombre}'!")
            return "victoria", monstruo["nombre"], dano_rec

        print(f"\n--- Turno del monstruo {monstruo['nombre']} ---")
        danio_monstruo = max(1, monstruo["ataque"] - Heroe.defensa)
        Heroe.vida -= danio_monstruo
        dano_rec += danio_monstruo

        print(f"{monstruo['nombre']} te ha atacado y te infligio {danio_monstruo} de danio. (Tu HP: {max(0, Heroe.vida)})(Tu defensa: {max(0, Heroe.defensa)})")
        if Heroe.vida <= 0:
            print(f"\n{Heroe.nombre} ha caido en combate por {monstruo['nombre']}... DERROTA!")
            return "derrota", monstruo["nombre"], dano_rec


# ==============================================================================
# MODULO 5: ITEMS Y REPORTES (Integrante 5)
# ==============================================================================

class Est_Partida():
    def __init__(self):
        self.salas_exp = 0
        self.oro_total = 0
        self.max_dano_s = 0
        self.sala_max_dano = 0
        self.max_tesoro = 0
        self.monst_dificil = ""
        self.max_dano_m = 0
        self.items_uso = 0

    def add_dano_s(self, danio, num_sala=0):
        if danio > self.max_dano_s:
            self.max_dano_s = danio
            self.sala_max_dano = num_sala

    def add_monst(self, nombre, danio):
        if danio > self.max_dano_m:
            self.max_dano_m = danio
            self.monst_dificil = nombre

    def add_tesoro(self, oro):
        self.oro_total = self.oro_total + oro
        if oro > self.max_tesoro:
            self.max_tesoro = oro

    def calc_report(self, heroe):
        print("\n--- REPORTE FINAL DE EXPLORACION ---")
        print(f"Heroe: {heroe.nombre} (Nivel {heroe.nivel})")
        print(f"Salas exploradas: {self.salas_exp}")
        print(f"Oro total recolectado: {self.oro_total}")
        print(f"Tesoro mas valioso: {self.max_tesoro} de oro")
        if self.sala_max_dano > 0:
            print(f"Mayor danio sufrido en sala: {self.max_dano_s} pts (Sala {self.sala_max_dano})")
        else:
            print(f"Mayor danio sufrido en sala: {self.max_dano_s}")
        if self.monst_dificil:
            print(f"Monstruo mas dificil: {self.monst_dificil} ({self.max_dano_m} pts danio)")
        print(f"Items consumidos: {self.items_uso}")

        # Metricas
        jugados = vic_clase[heroe.rol]["jug"]
        victorias = vic_clase[heroe.rol]["vic"]
        porcentaje = (victorias / jugados * 100) if jugados > 0 else 0
        print(f"Porcentaje de victorias ({heroe.rol}): {porcentaje:.2f}%")
        print("------------------------------------")

    # Propiedades publicas: acceso controlado a los atributos privados.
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
    def max_dano_s(self):
        return self.__max_dano_s

    @max_dano_s.setter
    def max_dano_s(self, valor):
        self.__max_dano_s = max(0, valor)

    @property
    def sala_max_dano(self):
        return self.__sala_max_dano

    @sala_max_dano.setter
    def sala_max_dano(self, valor):
        self.__sala_max_dano = max(0, valor)

    @property
    def max_tesoro(self):
        return self.__max_tesoro

    @max_tesoro.setter
    def max_tesoro(self, valor):
        self.__max_tesoro = max(0, valor)

    @property
    def monst_dificil(self):
        return self.__monst_dificil

    @monst_dificil.setter
    def monst_dificil(self, valor):
        self.__monst_dificil = valor

    @property
    def max_dano_m(self):
        return self.__max_dano_m

    @max_dano_m.setter
    def max_dano_m(self, valor):
        self.__max_dano_m = max(0, valor)

    @property
    def items_uso(self):
        return self.__items_uso

    @items_uso.setter
    def items_uso(self, valor):
        self.__items_uso = max(0, valor)


class Item:
    def __init__(self, nombre, tipo, valor):
        self.__nombre = nombre
        self.__tipo = tipo
        self.__valor = valor

    def aplicar(self, heroe):
        if self.tipo == "pocion":
            heroe.vida += self.valor
            if heroe.vida > heroe.vida_max:
                heroe.vida = heroe.vida_max
            print(f"[{heroe.nombre} uso {self.nombre}: +{self.valor} PV]")
        elif self.tipo == "arma":
            heroe.ataque += self.valor
            print(f"[{heroe.nombre} equipo {self.nombre}: +{self.valor} ATK]")
        elif self.tipo == "armadura":
            heroe.defensa += self.valor
            print(f"[{heroe.nombre} equipo {self.nombre}: +{self.valor} DEF]")

    # Propiedades publicas: acceso controlado a los atributos privados.
    @property
    def nombre(self):
        return self.__nombre

    @property
    def tipo(self):
        return self.__tipo

    @property
    def valor(self):
        return self.__valor



# ==============================================================================
# MODULO 1: CONTROLADOR PRINCIPAL Y MENU
# ==============================================================================

class Partida:
    def __init__(self):
        self.__heroe = None
        self.__mazmorra = None
        self.__dificultad = ""
        self.__estadisticas = Est_Partida()
        self.__gestor = GestionHeroes()

    def crear_personaje(self):
        print("\n--- CREACION DEL HEROE ---")
        nombre = input("Ingresa el nombre de tu heroe: ").strip()
        while not nombre:
            nombre = input("El nombre no puede estar vacio: ").strip()

        print("\nElige tu clase:")
        print("1. Guerrero")
        print("2. Picaro")
        print("3. Mago")
        rol = input("Ingrese una opcion (1-3): ").strip()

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

            if opcion == "1":
                if self.heroe.oro >= 10:
                    self.heroe.oro -= 10
                    self.heroe.inventario.append(Item("Pocion de vida", "pocion", 50))
                    print("Compraste Pocion de vida!")
                else:
                    print("No tienes suficiente oro.")
            elif opcion == "2":
                if self.heroe.oro >= 20:
                    self.heroe.oro -= 20
                    item_arma = Item(nombre_arma, "arma", 5)
                    self.heroe.inventario.append(item_arma)
                    item_arma.aplicar(self.heroe)
                    print(f"Compraste y equipaste {nombre_arma}!")
                else:
                    print("No tienes suficiente oro.")
            elif opcion == "3":
                if self.heroe.oro >= 20:
                    self.heroe.oro -= 20
                    item_armadura = Item(nombre_armadura, "armadura", 5)
                    self.heroe.inventario.append(item_armadura)
                    item_armadura.aplicar(self.heroe)
                    print(f"Compraste y equipaste {nombre_armadura}!")
                else:
                    print("No tienes suficiente oro.")
            elif opcion == "4":
                print("Gracias por tu visita a la tienda.")
                break
            else:
                print("Opcion invalida, intente de nuevo.")

    def ver_inventario(self):
        print(f"\n--- INVENTARIO DE {self.heroe.nombre.upper()} ---")
        if not self.heroe.inventario:
            print("Tu mochila esta vacia.")
        else:
            for i, it in enumerate(self.heroe.inventario, 1):
                print(f" {i}. {it.nombre} ({it.tipo} - Valor: +{it.valor})")

    def usar_item(self):
        pociones = [it for it in self.heroe.inventario if it.tipo == "pocion"]
        if not pociones:
            print("\nNo tienes pociones consumibles en tu mochila.")
            return

        print(f"\n--- USAR POCION ({self.heroe.vida}/{self.heroe.vida_max} HP) ---")
        for i, it in enumerate(pociones, 1):
            print(f" {i}. {it.nombre} (+{it.valor} HP)")
        print(f" {len(pociones) + 1}. Cancelar")

        opc = input(f"Seleccione una pocion (1-{len(pociones) + 1}): ").strip()
        if opc.isdigit():
            idx = int(opc) - 1
            if 0 <= idx < len(pociones):
                item = pociones[idx]
                self.heroe.inventario.remove(item)
                item.aplicar(self.heroe)
                self.estadisticas.items_uso += 1
            elif idx == len(pociones):
                print("Accion cancelada.")
            else:
                print("Opcion invalida.")
        else:
            print("Opcion invalida.")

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
                        self.crear_mazmorra(self.dificultad)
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

    # Propiedades publicas: acceso controlado a los atributos privados.
    @property
    def heroe(self):
        return self.__heroe

    @property
    def mazmorra(self):
        return self.__mazmorra

    @property
    def dificultad(self):
        return self.__dificultad

    @property
    def estadisticas(self):
        return self.__estadisticas

    @property
    def gestor(self):
        return self.__gestor



if __name__ == "__main__":
    juego = Partida()
    juego.menu()

