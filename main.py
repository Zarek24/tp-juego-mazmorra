import random

# ==============================================================================
# MODULO 2: CLASES DEL HEROE (Integrante 2)
# ==============================================================================
# TODO: Crear la clase Heroe.
# Atributos sugeridos: nombre, clase (Guerrero, Asesino, Mago), vida_max, vida,
#                      ataque, defensa, oro, nivel, exp.
# Metodos a programar:
#   - ver_estado(self): muestra las estadisticas del heroe.
#   - ganar_exp(self, pts): suma exp y llama a subir_nivel si corresponde.
#   - subir_nivel(self): aumenta nivel y atributos.


# TODO: Crear la clase Heroe.

class Heroe:
    def __init__(self, nombre, rol, vida, ataque, defensa, oro, nivel, exp):
        self.nombre = nombre
        self.rol = rol
        self.vida_max = vida
        self.vida = vida
        self.ataque = ataque
        self.defensa = defensa
        self.oro = oro
        self.nivel = nivel
        self.exp = exp
        self.exp_necesaria = 100
        self.inventario = []
    def ganar_exp(self, pts):
        print(f"{self.nombre} ganó {pts} puntos de experiencia.")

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

        print(f"\n¡{self.nombre} subió al nivel {self.nivel}!")
        print(f"Vida máxima: {self.vida_max}")
        print(f"Ataque: {self.ataque}")
        print(f"Defensa: {self.defensa}")
        print(f"Próxima EXP necesaria: {self.exp_necesaria}")

    def ver_estado(self):
        print("\n--------------- ESTADO DEL HÉROE ----------------")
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
            print(f"Probabilidad de crítico: {self.critico}%")

        if self.rol == "Mago":
            print(f"Maná: {self.mana}/{self.mana_max}")

        inventario_texto = [item.nombre for item in self.inventario] if self.inventario else "Vacío"
        print(f"Inventario: {inventario_texto}")


class Guerrero(Heroe):
    def __init__(self, nombre):
        self.nombre = nombre
        self.rol = "Guerrero"
        self.vida_max = 150
        self.vida = 150
        self.ataque = 20
        self.defensa = 10
        self.oro = 10
        self.nivel = 1
        self.exp = 0
        self.exp_necesaria = 100
        self.inventario = []


class Picaro(Heroe):
    def __init__(self, nombre):
        self.nombre = nombre
        self.rol = "Picaro"
        self.vida_max = 100
        self.vida = 100
        self.ataque = 10
        self.defensa = 10
        self.oro = 100
        self.nivel = 1
        self.exp = 0
        self.exp_necesaria = 100
        self.critico = 25
        self.inventario = []

    def ataque_critico(self):
        if random.randint(1, 100) <= self.critico:
            return self.ataque * 2
        else:
            return self.ataque


class Mago(Heroe):
    def __init__(self, nombre):
        self.nombre = nombre
        self.rol = "Mago"
        self.vida_max = 100
        self.vida = 100
        self.ataque = 15
        self.defensa = 5
        self.oro = 35
        self.nivel = 1
        self.exp = 0
        self.exp_necesaria = 100
        self.mana_max = 100
        self.mana = 100
        self.inventario = []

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



class GestionHeroes:
    def __init__(self):
        self.heroes = []

    def agregar_heroe(self, heroe):
        self.heroes.append(heroe)

    def listar_heroes(self):
        if len(self.heroes) == 0:
            print("\nNo hay héroes registrados actualmente.")
            return

        print("\n========== Lista de los Héroes registrados ==========")

        for i, heroe in enumerate(self.heroes):
            print(f"\nHéroe {i + 1}")
            print(f"Nombre: {heroe.nombre}")
            print(f"Clase: {heroe.rol}")
            print(f"Nivel: {heroe.nivel}")
            print(f"Vida: {heroe.vida}/{heroe.vida_max}")
            print(f"Ataque: {heroe.ataque}")
            print(f"Defensa: {heroe.defensa}")
            print(f"Oro: {heroe.oro}")

    def editar_heroe(self, nombre):
        for heroe in self.heroes:
            if heroe.nombre == nombre:
                nuevo_nombre = input("Ingrese el nuevo nombre del heroe: ")

                if nuevo_nombre != "":
                    heroe.nombre = nuevo_nombre

                print("Héroe editado correctamente.")
                return

        print("No se encontró el héroe seleccionado.")

    def eliminar_heroe(self, nombre):
        for heroe in self.heroes:
            if heroe.nombre == nombre:
                self.heroes.remove(heroe)
                print("Héroe eliminado correctamente.")
                return

        print("No se encontró el héroe.")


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
# MODULO 3: CLASES DE MAZMORRA Y SALAS
# ==============================================================================

class Sala:
    def __init__(self, num, tipo, dif):
        self.num = num
        self.tipo = tipo
        self.dif = dif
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


class Mazmorra:
    def __init__(self, num_salas):
        self.num_salas = num_salas
        self.salas = []
        self.pos_actual = 0
        self.completada = False
        self.rutas = []

        self.crear_rutas()
        self.gen_mazmorra()


    def crear_rutas(self):
        self.rutas = [

            {
                "der": "A la derecha aparece un campo verde. El lugar parece tranquilo y desprende un aroma agradable.",
                "izq": "A la izquierda observas un objeto brillante a lo lejos, pero la oscuridad no permite distinguir que es.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha escuchas el sonido del agua. Parece provenir de una pequeña fuente oculta entre las rocas.",
                "izq": "A la izquierda encuentras unas antorchas encendidas y huellas que se internan en un pasillo oscuro.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha encuentras una puerta antigua ligeramente abierta. Una luz dorada sale desde su interior.",
                "izq": "A la izquierda hay un sendero cubierto de flores y vegetacion. Parece tranquilo, aunque algo se mueve entre las plantas.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            },

            {
                "der": "A la derecha puedes ver una fogata encendida y restos de un antiguo campamento abandonado.",
                "izq": "A la izquierda escuchas el sonido de monedas cayendo detras de una enorme puerta de piedra.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha ves un pequeño cofre cubierto de polvo en medio del pasillo.",
                "izq": "A la izquierda una corriente de aire fresco sale de una cueva iluminada por cristales azules.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            },

            {
                "der": "A la derecha encuentras varias monedas en el suelo formando un camino hacia una habitacion oscura.",
                "izq": "A la izquierda observas una pequeña zona iluminada donde crecen plantas y hongos de diferentes colores.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            },

            {
                "der": "A la derecha escuchas una suave melodia proveniente de una sala iluminada por antiguas velas.",
                "izq": "A la izquierda encuentras un corredor estrecho cubierto de marcas y rasguños sobre las paredes.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha observas una estatua sosteniendo una gema brillante entre sus manos de piedra.",
                "izq": "A la izquierda se encuentra una sala con un pequeño estanque de agua clara y completamente tranquila.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            },

            {
                "der": "A la derecha encuentras un corredor cubierto por una neblina ligera con un aroma dulce.",
                "izq": "A la izquierda escuchas un sonido metalico que parece provenir de un objeto oculto.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha hay una habitacion con camas antiguas y una chimenea que todavia conserva calor.",
                "izq": "A la izquierda observas una espada brillante clavada en el suelo de una sala oscura.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha ves una mesa antigua cubierta de alimentos que parecen sorprendentemente frescos.",
                "izq": "A la izquierda aparece un pasillo con pequeñas piedras brillantes esparcidas por el suelo.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha escuchas el canto de pequeños pajaros provenientes de una abertura entre las rocas.",
                "izq": "A la izquierda observas unas cadenas rotas y un cofre cerrado al fondo de una antigua celda.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha un sendero de piedra esta cubierto por hojas verdes y pequeñas flores.",
                "izq": "A la izquierda una luz rojiza parpadea desde una habitacion llena de sombras.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha encuentras una fuente con agua transparente y varios asientos de piedra alrededor.",
                "izq": "A la izquierda se escucha el sonido de algo pesado arrastrandose detras de una puerta.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha observas un altar cubierto con monedas y pequeñas piedras brillantes.",
                "izq": "A la izquierda encuentras una habitacion silenciosa cubierta por hierbas medicinales.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            },

            {
                "der": "A la derecha una puerta de madera tiene dibujado un simbolo dorado que brilla ligeramente.",
                "izq": "A la izquierda una corriente de aire calido llega desde una zona iluminada por varias antorchas.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            },

            {
                "der": "A la derecha observas un puente de piedra que cruza sobre un pequeño rio subterraneo.",
                "izq": "A la izquierda un pequeño objeto plateado refleja la luz desde el final del pasillo.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha aparece una sala cubierta de musgo donde se siente una temperatura agradable.",
                "izq": "A la izquierda escuchas un gruñido lejano junto al sonido de varias monedas chocando entre si.",
                "der1": "descanso",
                "der2": "trampa",
                "izq1": "tesoro",
                "izq2": "monstruo"
            },

            {
                "der": "A la derecha encuentras una mochila vieja abandonada junto a varias monedas esparcidas.",
                "izq": "A la izquierda observas un jardin subterraneo iluminado por pequeños cristales en las paredes.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            },

            {
                "der": "A la derecha hay una sala con una gran mesa de piedra y varios objetos brillantes encima.",
                "izq": "A la izquierda encuentras un camino cubierto de plantas aromaticas que conduce hacia una zona tranquila.",
                "der1": "tesoro",
                "der2": "monstruo",
                "izq1": "descanso",
                "izq2": "trampa"
            }
        ]
    def gen_mazmorra(self):
        self.salas = []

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
            print()
            print("La mazmorra ya fue completada.")
            return None

        if self.pos_actual >= len(self.salas):
            print()
            print("No existen mas salas.")
            return None

        sala = self.salas[self.pos_actual]

        self.pos_actual += 1

        return sala

    def elegir_camino(self):
        pos = random.randint(0, len(self.rutas) - 1)
        escena = self.rutas.pop(pos)

        print()
        print("Te encuentras frente a dos caminos.")
        print("Debes decidir por donde continuar.")

        print()
        print("1. Camino de la derecha")
        print(escena["der"])

        print()
        print("2. Camino de la izquierda")
        print(escena["izq"])
        while True:
            opcion = input("¿Que camino eliges? (1-2): ")

            if opcion == "1":
                azar = random.randint(1, 2)

                if azar == 1:
                    tipo = escena["der1"]
                else:
                    tipo = escena["der2"]
                return tipo

            elif opcion == "2":
                azar = random.randint(1, 2)

                if azar == 1:
                    tipo = escena["izq1"]
                else:
                    tipo = escena["izq2"]
                return tipo

            else:
                print("Opcion invalida.")
                print("Ingrese 1 o 2.")

    def sala_desc(self, sala, heroe):
        frases = [
            "El lugar resulta ser seguro y decides descansar.",
            "Encuentras un pequeño refugio donde puedes recuperar tus fuerzas.",
            "La zona esta tranquila. Te sientas unos minutos antes de continuar.",
            "Descubres que no existe ningun peligro cercano y aprovechas para descansar."
        ]

        pos = random.randint(0, len(frases) - 1)
        print()
        print("Sala de descanso")
        print(frases[pos])

        vida_rec = random.randint(10, 20)

        vida_ant = heroe.vida

        heroe.vida += vida_rec

        if heroe.vida > heroe.vida_max:
            heroe.vida = heroe.vida_max

        vida_real = heroe.vida - vida_ant

        print()
        print("Recuperaste", vida_real, "puntos de vida.")
        print("Vida actual:", heroe.vida, "/", heroe.vida_max)

    def sala_trampa(self, sala, heroe):
        frases = [
            "Una planta venenosa libera una nube toxica.",
            "El suelo cede y activa una trampa escondida.",
            "Una flecha venenosa sale disparada desde la pared.",
            "Una criatura venenosa escondida entre las rocas te ataca.",
            "Una extraña niebla venenosa comienza a llenar el corredor.",
            "Al pisar una piedra escuchas un mecanismo activarse debajo del suelo."
        ]

        pos = random.randint(0, len(frases) - 1)

        print()
        print("Caiste en una trampa.")
        print(frases[pos])

        danio = random.randint(5, 10)

        danio = danio * sala.dif

        heroe.vida -= danio

        if heroe.vida < 0:
            heroe.vida = 0

        print()
        print("Pierdes", danio, "puntos de vida.")
        print("Vida actual:", heroe.vida, "/", heroe.vida_max)
        if heroe.vida == 0:
            print()
            print("El heroe ha sido derrotado.")

    def sala_tesoro(self, sala, heroe):
        frases = [
            "El brillo provenia de un antiguo cofre.",
            "Encuentras una bolsa llena de monedas.",
            "Descubres un cofre escondido detras de unas rocas.",
            "El misterioso objeto resulta ser un pequeño tesoro.",
            "Entre los restos de una antigua expedicion encuentras varias monedas.",
            "Dentro de una caja cubierta de polvo encuentras un conjunto de monedas antiguas."
        ]
        pos = random.randint(0, len(frases) - 1)
        print()
        print("Encontraste un tesoro.")
        print(frases[pos])
        oro_gan = random.randint(10, 30)

        oro_gan = oro_gan * sala.dif
        heroe.oro += oro_gan
        print()
        print("Obtienes", oro_gan, "monedas de oro.")
        print("Oro actual:", heroe.oro)

    def sala_monst(self, sala, heroe):
        frases = [
            "El objeto brillante era un señuelo. Una criatura aparece desde la oscuridad.",
            "Escuchas un fuerte rugido detras de ti. No estabas solo en este lugar.",
            "Las huellas pertenecian a una criatura que ahora bloquea tu camino.",
            "Cuando intentas acercarte, una criatura salta desde las sombras.",
            "Una enorme sombra comienza a moverse frente a ti. Algo estaba esperando tu llegada.",
            "El sonido que escuchabas se vuelve cada vez mas fuerte hasta que aparece una criatura."
        ]

        pos = random.randint(0, len(frases) - 1)

        print()
        print("Aparece un monstruo.")
        print(frases[pos])

        print()
        print("Dificultad del enemigo:", sala.dif)
        monstruo = generarMonstruo(sala.dif)
        resultado = iniciarcombate(heroe, monstruo)
        return resultado


    def evento_sala(self, sala, heroe):
        if sala.tipo == "descanso":
            self.sala_desc(sala, heroe)
            return "descanso"

        elif sala.tipo == "trampa":
            self.sala_trampa(sala, heroe)
            return "trampa"

        elif sala.tipo == "tesoro":
            self.sala_tesoro(sala, heroe)
            return "tesoro"

        elif sala.tipo == "monstruo":
            return self.sala_monst(sala, heroe)

    def expl_sala(self, heroe):
        sala = self.prox_sala()

        if sala is None:
            return "fin"

        sala.visitada = True

        print()
        print("Sala", sala.num, "de", self.num_salas)

        if sala.tipo == "salida":
            print()
            print("Despues de un largo recorrido, observas una enorme puerta iluminada.")
            print("Al acercarte puedes sentir el aire del exterior atravesar la entrada.")
            print("Te das cuenta de que finalmente has encontrado la salida.")
            print()
            print("Mazmorra completada.")

            self.completada = True

            return "salida"

        print()
        print("Dificultad de la zona:", sala.dif)

        tipo = self.elegir_camino()

        sala.tipo = tipo

        print()
        print("Has elegido continuar por ese camino.")
        return self.evento_sala(sala, heroe)


# ==============================================================================
# MODULO 4: MONSTRUOS Y COMBATE (Integrante 4)
# ==============================================================================

def generarMonstruo(nivel_mazmorra):
    monstruos = {
        "monstruo1" : {"nombre": "El Gato", "hp": 15, "ataque": 7, "defensa": 50, "oro": 5, "exp": 20},
        "monstruo2" : {"nombre": "Payaso", "hp": 25, "ataque": 25, "defensa": 30, "oro": 80, "exp": 10},
        "monstruo3" : {"nombre": "Zombies", "hp": 30, "ataque": 15, "defensa": 5, "oro": 20, "exp": 5},
        "monstruo4" : {"nombre": "Leviatan", "hp": 100, "ataque": 50, "defensa": 10, "oro": 100, "exp": 50}, 
    } 
    # Selección ponderada o aleatoria según el nivel
    monstruoBase = random.choice(list(monstruos.values()))
    monstruo = monstruoBase.copy() #Copia para que no se modifique el valor del diccionario original
    # Escalar ligeramente según el nivel de la mazmorra
    monstruo["hp"] += int(nivel_mazmorra * 10)
    monstruo["ataque"] += int(nivel_mazmorra * 3)
    monstruo["defensa"] += int(nivel_mazmorra * 1.5)
    monstruo["oro"] += int(nivel_mazmorra * 1.5)
    monstruo["exp"] += int(nivel_mazmorra * 1.5)
    return monstruo

def iniciarcombate(Heroe, monstruo):
    print(f"¡COMBATE INICIADO! {Heroe.nombre} VS {monstruo['nombre']} ({monstruo['hp']} HP)")
    while (Heroe.vida > 0 and monstruo["hp"] > 0):
        # Turno del Héroe
        print(f"\n--- Tu turno ({Heroe.vida} HP) ---")
        print("1. Atacar")
        print("2. Intentar huir")
        opcion = input("Elige una acción (Ingresar dato correcto o perderás el turno): ")
        match opcion:
            case "1":
                dañoHeroe = max(5, Heroe.ataque - monstruo["defensa"])
                monstruo["hp"] -= dañoHeroe
                print(f"Atacas a {monstruo['nombre']} y le infliges {dañoHeroe} de daño. (HP Monstruo: {max(0, monstruo['hp'])}) (Defensa Monstruo: {max(0, monstruo['defensa'])})")
            case "2":
                if (random.randint(1, 100) <= 5):
                    print("Lograste huir del combate exitosamente.")
                    return "huida"
                else:
                    print("\n¡¡NO LOGRASTE HUIR DEL COMBATE!!")
            case _:
                print("Dato incorrecto. Pierdes turno")

        if monstruo["hp"] <= 0:
            print(f"\n¡Has derrotado a {monstruo['nombre']}!")
            Heroe.oro += int(monstruo["oro"])
            Heroe.ganar_exp(int(monstruo["exp"]))
            print(f"Recompensas obtenidas: +{int(monstruo['oro'])} de oro, +{int(monstruo['exp'])} de experiencia.")
            return "victoria"
        
        #Turno del monstruo
        print(f"\n--- Turno del monstruo {monstruo['nombre']} ---")
        daño_monstruo = max(1, monstruo["ataque"] - Heroe.defensa) #uso del max para impedir que el daño del monstruo cure al personaje por si su defensa en mayor al atque del monstruo
        Heroe.vida -= daño_monstruo
        print(f"{monstruo['nombre']} te ha atacado y te infligió {daño_monstruo} de daño. (Tu HP: {max(0, Heroe.vida)})(Tu defensa: {max(0, Heroe.defensa)})")
        if Heroe.vida <= 0:
            print(f"\n{Heroe.nombre} ha caído en combate por {monstruo['nombre']}... ¡DERROTA!")
            return "derrota"


# ==============================================================================
# MODULO 5: ITEMS Y REPORTES (Integrante 5)
# ==============================================================================
# TODO: Crear la clase Item y la logica de reportes.
# Item:
#   - Atributos: nombre, tipo, valor.
#   - Metodos: aplicar(self, heroe).
# Reportes:
#   - Mostrar salas recorridas, oro acumulado y resumen de partida.

# Estadisticas de la partida 
class Est_Partida():
    def __init__(self):
        self.salas_exp = 0    # exp = exploradas
        self.oro_total = 0    
        self.max_daño_s = 0   # Daño máximo en una sala
        self.max_tesoro = 0   # Tesoro más valioso
        self.monst_dificil = ""  # Monstruo que hizo más daño
        self.max_daño_m = 0   # Daño maximo del mostruo
        self.items_uso = 0    # Cantidad de ítems usados
        
    def add_daño_s(self, daño):       # guarda los datos de si en esta sala se sufrio el daño maximo 
        if daño > self.max_daño_s:
            self.max_daño_s = daño

    def add_monst(self, nombre, daño):   # registra si este monstruo hizo el daño maximo
        if daño > self.max_daño_m:
            self.max_daño_m = daño
            self.monst_dificil = nombre

    def add_tesoro(self, oro): #calculo de el oro y cual es el mayor tesoro
        self.oro_total = self.oro_total + oro
        if oro > self.max_tesoro:
            self.max_tesoro = oro

    def calc_report(self, heroe): # Reporte final de la partida
        print("\n--- REPORTE FINAL DE EXPLORACIÓN ---")
        print(f"Héroe: {heroe.nombre} (Nivel {heroe.nivel})")
        print(f"Salas exploradas: {self.salas_exp}")
        print(f"Oro total recolectado: {self.oro_total}")
        print(f"Tesoro más valioso: {self.max_tesoro} de oro")
        print(f"Mayor daño sufrido en sala: {self.max_daño_s}")
        if self.monst_dificil:
            print(f"Monstruo más difícil: {self.monst_dificil} ({self.max_daño_m} pts daño)")
        print(f"Ítems consumidos: {self.items_uso}")
        print("------------------------------------")

class Item:
    def __init__(self, nombre, tipo, valor):
        self.nombre = nombre
        self.tipo = tipo  # 'pocion', 'arma', 'armadura'
        self.valor = valor

    def aplicar(self, heroe):
        # Efecto al usar el item en el heroe
        if self.tipo == "pocion":
            heroe.vida += self.valor
            if heroe.vida > heroe.vida_max:
                heroe.vida = heroe.vida_max
            print(f"{heroe.nombre} utilizó {self.nombre} y recuperó {self.valor} de vida.")


# ==============================================================================
# MODULO 1: CONTROLADOR PRINCIPAL Y MENU (Integrante 1 - Tu parte)
# ==============================================================================

class Partida:
    def __init__(self):
        # Atributos de la partida (empiezan vacíos hasta que el usuario juegue)
        self.heroe = None
        self.mazmorra = None
        self.dificultad = ""
        self.estadisticas = Est_Partida()

    def crear_personaje(self):
        print("\n--- CREACIÓN DEL HÉROE ---")
        nombre = input("Ingresa el nombre de tu héroe: ").strip()
        while not nombre:
            nombre = input("El nombre no puede estar vacío: ").strip()

        print("\nElige tu clase:")
        print("1. Guerrero")
        print("2. Picaro")
        print("3. Mago")
        rol = input("Ingrese una opción (1-3): ").strip()

        if rol == "1":
            self.heroe = Guerrero(nombre)
        elif rol == "2":
            self.heroe = Picaro(nombre)
        elif rol == "3":
            self.heroe = Mago(nombre)
        else:
            print("Opción inválida, se asigna Guerrero por defecto.")
            self.heroe = Guerrero(nombre)

        print(f"\n¡Héroe '{self.heroe.nombre}' creado con éxito como {self.heroe.rol}!")
        print(f"Oro disponible: {self.heroe.oro} monedas.")
        self.heroe.ver_estado()
        
    def crear_mazmorra(self, dificultad):
        print("\nCreando mazmorra...")
        self.dificultad = dificultad
        if dificultad == "1":
            num_salas = 11
        elif dificultad == "2":
            num_salas = 15
        elif dificultad == "3":
            num_salas = 20
        else:
            num_salas = 11

        self.mazmorra = Mazmorra(num_salas)
        print(f"Mazmorra generada con {num_salas} salas.")

    def tienda(self):
        """Conecta con la clase Item del Módulo 5 y el inventario del héroe."""
        while True:
            print("\n--- TIENDA DE LA VILLA ---")
            print(f"Oro de {self.heroe.nombre}: {self.heroe.oro} monedas")
            print("1. Poción de vida (+50 HP) - 10 monedas")
            print("2. Poción mayor de curación (+100 HP) - 20 monedas")
            print("3. Salir de la tienda")
            opcion = input("Ingrese una opción (1-3): ").strip()

            if opcion == "1":
                precio = 10
                if self.heroe.oro >= precio:
                    self.heroe.oro -= precio
                    item_pocion = Item("Poción de vida", "pocion", 50)
                    self.heroe.inventario.append(item_pocion)
                    print(f"¡Compraste '{item_pocion.nombre}'! Se guardó en tu inventario.")
                else:
                    print("No tienes suficiente oro.")

            elif opcion == "2":
                precio = 20
                if self.heroe.oro >= precio:
                    self.heroe.oro -= precio
                    item_pocion = Item("Poción mayor de curación", "pocion", 100)
                    self.heroe.inventario.append(item_pocion)
                    print(f"¡Compraste '{item_pocion.nombre}'! Se guardó en tu inventario.")
                else:
                    print("No tienes suficiente oro.")

            elif opcion == "3":
                print("Gracias por tu visita a la tienda.")
                break
            else:
                print("Opción inválida, intente de nuevo.")

    def ver_inventario(self):
        """Muestra los items que el heroe ha comprado o recolectado."""
        print(f"\n--- INVENTARIO DE {self.heroe.nombre.upper()} ---")
        if not self.heroe.inventario:
            print("Tu mochila está vacía.")
        else:
            for i, it in enumerate(self.heroe.inventario, 1):
                print(f" {i}. {it.nombre} ({it.tipo} - Valor: +{it.valor})")

    def usar_item(self):
        """Permite al héroe consumir un ítem de su inventario."""
        if not self.heroe.inventario:
            print("\nTu mochila está vacía. No tienes ítems para usar.")
            return

        print(f"\n--- USAR ÍTEM ({self.heroe.vida}/{self.heroe.vida_max} HP) ---")
        for i, it in enumerate(self.heroe.inventario, 1):
            print(f" {i}. {it.nombre} (+{it.valor} vida)")
        print(f" {len(self.heroe.inventario) + 1}. Cancelar")

        opc = input(f"Seleccione un ítem (1-{len(self.heroe.inventario) + 1}): ").strip()
        if opc.isdigit():
            idx = int(opc) - 1
            if 0 <= idx < len(self.heroe.inventario):
                item = self.heroe.inventario.pop(idx)
                item.aplicar(self.heroe)
                self.estadisticas.items_uso += 1
            elif idx == len(self.heroe.inventario):
                print("Acción cancelada.")
            else:
                print("Opción inválida.")
        else:
            print("Opción inválida.")

    def explorar_mazmorra(self):
        """Gestiona el avance por las salas de la mazmorra."""
        print("\n==============================================")
        print("||   ¡INICIANDO EXPLORACIÓN DE LA MAZMORRA! ||")
        print("==============================================")

        oro_inicial = self.heroe.oro

        while not self.mazmorra.completada and self.heroe.vida > 0:
            print(f"\n--- ESTADO: {self.heroe.nombre} ({self.heroe.vida}/{self.heroe.vida_max} HP) | Oro: {self.heroe.oro} ---")
            print("1. Avanzar a la siguiente sala")
            print("2. Ver estado del héroe")
            print("3. Ver inventario")
            print("4. Usar poción / ítem")
            print("5. Retirarse de la mazmorra")
            opc = input("Seleccione una opción (1-5): ").strip()

            if opc == "1":
                vida_antes = self.heroe.vida
                oro_antes = self.heroe.oro

                res = self.mazmorra.expl_sala(self.heroe)
                self.estadisticas.salas_exp += 1

                # Registrar daño sufrido en sala para estadísticas
                daño_sala = max(0, vida_antes - self.heroe.vida)
                if daño_sala > 0:
                    self.estadisticas.add_daño_s(daño_sala)

                # Registrar tesoro si se ganó oro
                oro_ganado = max(0, self.heroe.oro - oro_antes)
                if oro_ganado > 0:
                    self.estadisticas.add_tesoro(oro_ganado)

                if res == "derrota" or self.heroe.vida <= 0:
                    print(f"\n💀 {self.heroe.nombre} ha caído... Fin de la exploración.")
                    break
                elif res == "huida":
                    print("\nLograste huir del combate y te mantienes alerta.")
                elif res == "salida":
                    print(f"\n🎉 ¡Felicidades! {self.heroe.nombre} ha completado la mazmorra.")
                    break

            elif opc == "2":
                self.heroe.ver_estado()
            elif opc == "3":
                self.ver_inventario()
            elif opc == "4":
                self.usar_item()
            elif opc == "5":
                confirm = input("¿Seguro que deseas retirarte? (s/n): ").strip().lower()
                if confirm == "s":
                    print("\nDecides retirarte de la mazmorra con vida.")
                    break
            else:
                print("Opción inválida.")

        self.estadisticas.oro_total = max(0, self.heroe.oro - oro_inicial)
        self.estadisticas.calc_report(self.heroe)

    def menu(self):
        while True:
            print("\n==============================================")
            print("||     Juego de las mazmorras de Aurora        ||")     
            print("================================================")
            print("1. Jugar")
            print("2. Salir")
            opcion = input("Ingrese una opción: ").strip()

            if opcion == "1":
                # 1. Creamos el personaje
                self.crear_personaje()

                # 2. Elegimos la dificultad y creamos la mazmorra
                print("\nElija su dificultad:")
                print("1. Fácil (11 salas)")
                print("2. Normal (15 salas)")
                print("3. Difícil (20 salas)")
                dif = input("Ingrese la dificultad (1-3): ").strip()
                self.crear_mazmorra(dif)

                # 3. Flujo previo a entrar a la mazmorra
                while True:
                    print("\n--- PREPARACIÓN ANTES DE ENTRAR ---")
                    print("1. Ir a la Tienda (comprar ítems)")
                    print("2. Ver inventario")
                    print("3. Entrar a la mazmorra (Comenzar exploración)")
                    print("4. Volver al menú principal")
                    sub_opc = input("Seleccione una opción (1-4): ").strip()

                    if sub_opc == "1":
                        self.tienda()
                    elif sub_opc == "2":
                        self.ver_inventario()
                    elif sub_opc == "3":
                        print("\n[!] ¡Entrando a las profundidades de la mazmorra!")
                        self.explorar_mazmorra()
                        break
                    elif sub_opc == "4":
                        break
                    else:
                        print("Opción inválida.")

            elif opcion == "2":
                print("\nSaliendo del juego...")
                break
            else:
                print("Opción inválida, intente de nuevo.")


# Ejecución del juego
juego = Partida()
juego.menu()
