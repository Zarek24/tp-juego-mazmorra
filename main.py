import random
from abc import ABC, abstractmethod

vic_clase = {
    "Guerrero": {"jug": 0, "vic": 0},
    "Picaro": {"jug": 0, "vic": 0},
    "Mago": {"jug": 0, "vic": 0}
}


class Heroe(ABC):
    def __init__(self, nombre, rol, vida, ataque, defensa, oro, nivel, exp):
        self.nombre = nombre
        self.__rol = rol
        self.__vida = 0
        self.vida_max = vida
        self.vida = vida
        self.ataque = ataque
        self.defensa = defensa
        self.oro = oro
        self.nivel = nivel
        self.exp = exp
        self.__exp_necesaria = 100
        self.__inventario = []
        self.__items_usados = 0
        self.partidas_jugadas = 0
        self.total_salas = 0
        self.total_oro = 0
        self.ultimo_resultado = "Pendiente de explorar"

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
    def items_usados(self):
        return self.__items_usados

    def consumir(self, item):
        if item not in self.inventario or not item.consumible:
            return False
        if not item.aplicar_efecto(self):
            return False
        self.inventario.remove(item)
        self.__items_usados += 1
        return True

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

    @abstractmethod
    def habilidad_especial(self, enemigo):
        pass

    def opciones_especiales(self):
        return {"2": ("Habilidad especial", self.habilidad_especial)}

    def infligir_dano(self, enemigo, fuerza, defensa, minimo=5):
        danio = max(minimo, fuerza - defensa)
        enemigo.vida = max(0, enemigo.vida - danio)
        print(f"{self.nombre} inflige {danio} de danio a {enemigo.nombre}. (HP: {enemigo.vida})")
        return danio

    def atacar(self, enemigo):
        return self.infligir_dano(enemigo, self.ataque, enemigo.defensa)

    def restaurar_mana(self, cantidad):
        print("Este heroe no utiliza mana.")
        return False

    def recuperar_mana(self):
        pass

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
        print(f"|| Nombre: {self.nombre}                ")
        print(f"|| Clase: {self.rol}                    ")
        print(f"|| Vida: {self.vida}/{self.vida_max}     ")
        print(f"|| Ataque: {self.ataque}                     ")
        print(f"|| Defensa: {self.defensa}               ")
        print(f"|| Oro: {self.oro}                        ")
        print(f"|| Nivel: {self.nivel}                   ")
        print(f"|| EXP: {self.exp}                       ")
        print("----------------------------------------------------")

        inventario_texto = [item.nombre for item in self.inventario] if self.inventario else "Vacio"
        print(f"Inventario: {inventario_texto}")


class Guerrero(Heroe):
    def __init__(self, nombre):
        super().__init__(nombre, "Guerrero", 150, 20, 10, 10, 1, 0)

    def habilidad_especial(self, enemigo):
        print("[GOLPE FUERTE] Ataque con un 50% mas de fuerza.")
        return self.infligir_dano(enemigo, self.ataque * 3 // 2, enemigo.defensa)


class Picaro(Heroe):
    def __init__(self, nombre):
        super().__init__(nombre, "Picaro", 100, 10, 10, 100, 1, 0)
        self.critico = 25

    @property
    def critico(self):
        return self.__critico

    @critico.setter
    def critico(self, valor):
        self.__critico = max(0, min(valor, 100))

    def ataque_critico(self):
        if random.randint(1, 100) <= self.critico:
            return self.ataque * 2
        else:
            return self.ataque

    def atacar(self, enemigo):
        fuerza = self.ataque_critico()
        if fuerza > self.ataque:
            print("[CRITICO] Golpe critico del Picaro!")
        return self.infligir_dano(enemigo, fuerza, enemigo.defensa)

    def habilidad_especial(self, enemigo):
        print("[GOLPE PRECISO] Ignoras la mitad de la defensa.")
        return self.infligir_dano(enemigo, self.ataque, enemigo.defensa // 2)

    def ver_estado(self):
        super().ver_estado()
        print(f"Probabilidad de critico: {self.critico}%")


class Mago(Heroe):
    def __init__(self, nombre):
        super().__init__(nombre, "Mago", 100, 15, 5, 35, 1, 0)
        self.__mana = 0
        self.mana_max = 100
        self.mana = 100

    @property
    def mana_max(self):
        return self.__mana_max

    @mana_max.setter
    def mana_max(self, valor):
        self.__mana_max = max(0, valor)
        self.mana = self.__mana

    @property
    def mana(self):
        return self.__mana

    @mana.setter
    def mana(self, valor):
        self.__mana = max(0, min(valor, self.mana_max))

    def habilidad_especial(self, enemigo):
        fuerza = self.magia()
        if not fuerza:
            print("No tienes suficiente mana. Pierdes turno.")
            return 0
        print(f"[MAGIA] Mana restante: {self.mana}/{self.mana_max}")
        return self.infligir_dano(enemigo, fuerza, enemigo.defensa // 2, 10)

    def opciones_especiales(self):
        opciones = super().opciones_especiales()
        opciones["2"] = ("Lanzar magia (40 mana)", self.habilidad_especial)
        opciones["5"] = ("Curacion magica (100 mana)", self.curar)
        return opciones

    def ver_estado(self):
        super().ver_estado()
        print(f"Mana: {self.mana}/{self.mana_max}")

    def magia(self):
        costo = 40
        if self.mana >= costo:
            self.mana -= costo
            return self.ataque * 2
        else:
            return 0

    def curar(self, enemigo=None):
        costo = 100
        curacion = 30
        if self.mana >= costo:
            self.mana -= costo
            self.vida += curacion
            print(f"[CURACION] Vida: {self.vida}/{self.vida_max}")
            return curacion
        else:
            print("No tienes suficiente mana. Pierdes turno.")
            return 0

    def restaurar_mana(self, cantidad):
        self.mana += cantidad
        print(f"Mana: {self.mana}/{self.mana_max}")
        return True

    def recuperar_mana(self):
        recuperacion = 20
        self.mana += recuperacion
        print(f"[MANA] Mana actual: {self.mana}/{self.mana_max}")


class Item(ABC):
    def __init__(self, nombre, tipo, valor, consumible=True):
        self.__nombre = nombre
        self.__tipo = tipo
        self.__valor = valor
        self.__consumible = consumible

    @property
    def nombre(self):
        return self.__nombre

    @property
    def tipo(self):
        return self.__tipo

    @property
    def valor(self):
        return self.__valor

    @property
    def consumible(self):
        return self.__consumible

    @abstractmethod
    def aplicar_efecto(self, heroe):
        pass


class PocionVida(Item):
    def __init__(self):
        super().__init__("Pocion de vida", "pocion", 50)

    def aplicar_efecto(self, heroe):
        heroe.vida += self.valor
        print(f"Vida: {heroe.vida}/{heroe.vida_max}")
        return True


class PocionMana(Item):
    def __init__(self):
        super().__init__("Pocion de mana", "pocion", 40)

    def aplicar_efecto(self, heroe):
        return heroe.restaurar_mana(self.valor)


class ElixirFuerza(Item):
    def __init__(self):
        super().__init__("Elixir de fuerza", "elixir", 5)

    def aplicar_efecto(self, heroe):
        heroe.ataque += self.valor
        print(f"Ataque: {heroe.ataque}")
        return True


class Arma(Item):
    def __init__(self, nombre):
        super().__init__(nombre, "arma", 5, False)

    def aplicar_efecto(self, heroe):
        heroe.ataque += self.valor
        print(f"Equipaste {self.nombre}. Ataque: {heroe.ataque}")
        return True


class Armadura(Item):
    def __init__(self, nombre):
        super().__init__(nombre, "armadura", 5, False)

    def aplicar_efecto(self, heroe):
        heroe.defensa += self.valor
        print(f"Equipaste {self.nombre}. Defensa: {heroe.defensa}")
        return True


def usar_consumible(heroe):
    consumibles = [item for item in heroe.inventario if item.consumible]
    if not consumibles:
        print("No tienes objetos consumibles.")
        return False
    print("\n--- OBJETOS CONSUMIBLES ---")
    for i, item in enumerate(consumibles, 1):
        print(f"{i}. {item.nombre} (+{item.valor})")
    print(f"{len(consumibles) + 1}. Cancelar")
    opcion = input("Seleccione un objeto: ").strip()
    if opcion.isdigit():
        indice = int(opcion) - 1
        if 0 <= indice < len(consumibles):
            item = consumibles[indice]
            return heroe.consumir(item)
    print("Accion cancelada.")
    return False


class GestionHeroes:
    def __init__(self):
        self.__heroes = []

    @property
    def heroes(self):
        return self.__heroes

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


class Sala:
    def __init__(self, num, tipo, dif):
        self.__num = num
        self.__tipo = "pendiente"
        self.__dif = dif
        self.__visitada = False
        self.tipo = tipo

    @property
    def num(self):
        return self.__num

    @property
    def tipo(self):
        return self.__tipo

    @tipo.setter
    def tipo(self, valor):
        tipos = [
            "pendiente", "descanso", "trampa",
            "tesoro", "monstruo", "salida"
        ]
        if valor in tipos:
            self.__tipo = valor
        else:
            raise ValueError("Tipo de sala invalido.")

    @property
    def dif(self):
        return self.__dif

    @property
    def visitada(self):
        return self.__visitada

    @visitada.setter
    def visitada(self, valor):
        if type(valor) == bool:
            self.__visitada = valor
        else:
            raise ValueError("El estado de visita debe ser True o False.")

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
        if type(num_salas) != int or num_salas < 10:
            raise ValueError("La mazmorra debe tener al menos 10 salas.")

        self.__num_salas = num_salas
        self.__salas = []
        self.__pos_actual = 0
        self.__completada = False
        self.__rutas = []

        self.gen_mazmorra()

    @property
    def num_salas(self):
        return self.__num_salas

    @property
    def salas(self):
        return tuple(self.__salas)

    @property
    def pos_actual(self):
        return self.__pos_actual

    @pos_actual.setter
    def pos_actual(self, valor):
        if type(valor) == int and 0 <= valor <= self.__num_salas:
            self.__pos_actual = valor
        else:
            raise ValueError("Posicion de sala invalida.")

    @property
    def completada(self):
        return self.__completada

    @completada.setter
    def completada(self, valor):
        if type(valor) == bool:
            self.__completada = valor
        else:
            raise ValueError("El estado debe ser True o False.")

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
        self.__pos_actual = 0
        self.__completada = False
        self.crear_rutas()

        tercio = self.__num_salas // 3

        for i in range(1, self.__num_salas):
            if i <= tercio:
                dif = 1
            elif i <= tercio * 2:
                dif = 2
            else:
                dif = 3

            nueva_sala = Sala(i, "pendiente", dif)
            self.__salas.append(nueva_sala)

        salida = Sala(self.__num_salas, "salida", 0)
        self.__salas.append(salida)

    def reiniciar(self):
        self.gen_mazmorra()
        print("\nMazmorra reiniciada correctamente.")

    def prox_sala(self):
        if self.completada:
            print("\nLa mazmorra ya fue completada.")
            return None

        if self.pos_actual >= len(self.__salas):
            print("\nNo existen mas salas.")
            return None

        sala = self.__salas[self.__pos_actual]
        self.__pos_actual += 1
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

        heroe.recuperar_mana()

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
            pocion = PocionVida()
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

        return "sin_evento", "", 0

    def expl_sala(self, heroe):
        if heroe.vida == 0:
            print("El heroe ha sido derrotado y no puede explorar.")
            return "fin", "", 0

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

class Monstruo(ABC):
    def __init__(self, nombre, vida, ataque, defensa, oro, exp):
        self.__nombre = nombre
        self.__vida_max = max(1, vida)
        self.vida = vida
        self.__ataque = max(0, ataque)
        self.__defensa = max(0, defensa)
        self.__oro = max(0, oro)
        self.__exp = max(0, exp)

    @property
    def nombre(self):
        return self.__nombre

    @property
    def ataque(self):
        return self.__ataque

    @property
    def defensa(self):
        return self.__defensa

    @property
    def oro(self):
        return self.__oro

    @property
    def exp(self):
        return self.__exp

    @property
    def vida(self):
        return self.__vida
    @vida.setter
    def vida(self, valor):
        self.__vida = max(0, min(valor, self.__vida_max))

    @property
    def vida_max(self):
        return self.__vida_max

    @abstractmethod
    def habilidad_especial(self, heroe):
        pass

class Gato(Monstruo):
    def __init__(self, nivel):
        vida = 15 + nivel * 10
        ataque = 7 + nivel * 3
        defensa = 15 + int(nivel * 1.5)
        oro = 5 + int(nivel * 1.5)
        exp = 50 + int(nivel * 1.5)
        super().__init__("El Gato", vida, ataque, defensa, oro, exp)

    def habilidad_especial(self, heroe):
        print("El Gato utiliza ARAÑAZO!")
        danio = max(1, self.ataque * 2 - heroe.defensa)
        heroe.vida -= danio
        print(f"El Gato infligió {danio} de daño")

class Payaso(Monstruo):
    def __init__(self, nivel):
        vida = 20 + nivel * 10
        ataque = 25 + nivel * 3
        defensa = 20 + int(nivel * 1.5)
        oro = 80 + int(nivel * 1.5)
        exp = 10 + int(nivel * 1.5)
        super().__init__("Payaso", vida, ataque, defensa, oro, exp)

    def habilidad_especial(self, heroe):
        print("Payaso utiliza el GLOBO ROJO!")
        danio = max(1, self.ataque * 4 - heroe.defensa)
        heroe.vida -= danio
        print(f"Payaso infligió {danio} de daño")

class Zombies(Monstruo):
    def __init__(self, nivel):
        vida = 30 + nivel * 10
        ataque = 15 + nivel * 3
        defensa = 5 + int(nivel * 1.5)
        oro = 20 + int(nivel * 1.5)
        exp = 15 + int(nivel * 1.5)
        super().__init__("Zombies", vida, ataque, defensa, oro, exp)

    def habilidad_especial(self, heroe):
        print("Los zombies atacaron en masa!")
        danio = max(1, self.ataque * 3 - heroe.defensa)
        heroe.vida -= danio
        print(f"Los Zombies infligieron {danio} de daño")

class Leviatan(Monstruo):
    def __init__(self, nivel):
        vida = 100 + nivel * 10
        ataque = 50 + nivel * 3
        defensa = 10 + int(nivel * 1.5)
        oro = 100 + int(nivel * 1.5)
        exp = 50 + int(nivel * 1.5)
        super().__init__("Leviatan", vida, ataque, defensa, oro, exp)

    def habilidad_especial(self, heroe):
        print("Leviatan te muerde y te lleva a lo profundo del mar peruano!")
        danio = max(1, self.ataque * 2 - heroe.defensa)
        heroe.vida -= danio
        print(f"El Leviatan infligió {danio} de daño")

def generarMonstruo(nivel_mazmorra):
    azar = random.randint(1, 100)
    if azar <= 35:
        return Gato(nivel_mazmorra)
    elif azar <= 70:
        return Payaso(nivel_mazmorra)
    elif azar <= 95:
        return Zombies(nivel_mazmorra)
    return Leviatan(nivel_mazmorra)


def iniciarcombate(heroe, monstruo):
    print(f"COMBATE INICIADO! {heroe.nombre} VS {monstruo.nombre} ({monstruo.vida} HP)")
    dano_rec = 0

    while (heroe.vida > 0 and monstruo.vida > 0):
        print(f"\n--- Tu turno ({heroe.vida}/{heroe.vida_max} HP) ---")
        especiales = heroe.opciones_especiales()
        print("1. Atacar")
        print(f"2. {especiales['2'][0]}")
        print("3. Usar consumible")
        print("4. Intentar huir")
        for numero, (nombre, accion) in especiales.items():
            if numero != "2":
                print(f"{numero}. {nombre}")
        opcion = input("Elige una accion: ").strip()

        if opcion == "1":
            heroe.atacar(monstruo)
        elif opcion in especiales:
            nombre, accion = especiales[opcion]
            accion(monstruo)
        elif opcion == "3":
            if not usar_consumible(heroe):
                continue
        elif opcion == "4":
            if random.randint(1, 100) <= 20:
                print("Lograste huir del combate exitosamente.")
                return "huida", monstruo.nombre, dano_rec
            print("NO LOGRASTE HUIR DEL COMBATE!!")
        else:
            print("Dato incorrecto. Pierdes turno")

        if monstruo.vida <= 0:
            print(f"\nHas derrotado a {monstruo.nombre}!")
            heroe.oro += int(monstruo.oro)
            heroe.ganar_exp(int(monstruo.exp))
            print(f"Recompensas obtenidas: +{int(monstruo.oro)} de oro, +{int(monstruo.exp)} de experiencia.")
            heroe.recuperar_mana()
            if random.randint(1, 100) <= 35:
                botin = PocionVida()
                heroe.inventario.append(botin)
                print(f"[BOTIN] {monstruo.nombre} dejo caer una '{botin.nombre}'!")
            return "victoria", monstruo.nombre, dano_rec

        print(f"\n--- Turno del monstruo {monstruo.nombre} ---")

        vida_anterior = heroe.vida
        if random.randint(1, 100) <= 15:
            monstruo.habilidad_especial(heroe)
        else:
            danio_monstruo = max(1, monstruo.ataque - heroe.defensa)
            heroe.vida -= danio_monstruo
            print(f"{monstruo.nombre} te ha atacado y te infligio {vida_anterior - heroe.vida} de danio.")

        dano_rec += vida_anterior - heroe.vida
        print(f"Tu HP actual: {heroe.vida}")
        print(f"Tu defensa: {heroe.defensa}")

        if heroe.vida <= 0:
            print(f"\n{heroe.nombre} ha caido en combate por {monstruo.nombre}... DERROTA!")
            return "derrota", monstruo.nombre, dano_rec


class Est_Partida():
    def __init__(self):
        self.salas_exp = 0
        self.oro_total = 0
        self.__max_dano_s = 0
        self.__sala_max_dano = 0
        self.__max_tesoro = 0
        self.__monst_dificil = ""
        self.__max_dano_m = 0
        self.items_uso = 0
        self.__historial = []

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

    @property
    def historial(self):
        return self.__historial

    def registrar_sala(self, sala, resultado, vida, oro, danio, monstruo):
        self.__historial.append({
            "sala": sala.num,
            "tipo": sala.tipo,
            "resultado": resultado,
            "vida_final": vida,
            "oro_ganado": oro,
            "danio": danio,
            "monstruo": monstruo
        })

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

        jugados = vic_clase[heroe.rol]["jug"]
        victorias = vic_clase[heroe.rol]["vic"]
        porcentaje = (victorias / jugados * 100) if jugados > 0 else 0
        print(f"Porcentaje de victorias ({heroe.rol}): {porcentaje:.2f}%")
        print("------------------------------------")


class Partida:
    def __init__(self):
        self.__heroe = None
        self.__mazmorra = None
        self.__dificultad = ""
        self.__estadisticas = Est_Partida()
        self.__gestor = GestionHeroes()
        self.__exploraciones = []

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

    @property
    def exploraciones(self):
        return self.__exploraciones

    def menu(self):
        while True:
            print("\n==============================================")
            print("||          Las criptas de Aurora             ||")
            print("================================================")
            print("1. Jugar")
            print("2. Reportes de heroes (Historial)")
            print("3. Salir")
            print("4. Historial de exploraciones")
            opcion = input("Ingrese una opcion (1-4): ").strip()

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

            elif opcion == "4":
                self.ver_historial()

            elif opcion == "3":
                print("\nSaliendo del juego...")
                break
            else:
                print("Opcion invalida, intente de nuevo.")

    def ver_historial(self):
        if not self.exploraciones:
            print("No hay exploraciones registradas.")
            return
        for numero, exploracion in enumerate(self.exploraciones, 1):
            estadisticas = exploracion["estadisticas"]
            print(f"\nExploracion {numero}: {exploracion['heroe']} ({exploracion['clase']})")
            print(f"Resultado: {exploracion['resultado']} | Nivel: {exploracion['nivel']}")
            print(f"Oro ganado: {estadisticas.oro_total} | Consumibles: {estadisticas.items_uso}")
            for evento in estadisticas.historial:
                print(f"Sala {evento['sala']} ({evento['tipo']}): {evento['resultado']} | "
                      f"Vida: {evento['vida_final']} | Danio: {evento['danio']} | "
                      f"Oro: {evento['oro_ganado']} | Monstruo: {evento['monstruo'] or '-'}")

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
            productos = [
                (PocionVida(), 10, "+50 HP"),
                (Arma(nombre_arma), 20, "+5 ATK"),
                (Armadura(nombre_armadura), 20, "+5 DEF")
            ]
            if self.heroe.rol == "Mago":
                productos.append((PocionMana(), 10, "+40 MP"))
            productos.append((ElixirFuerza(), 20, "+5 ATK permanente"))
            salida = len(productos) + 1

            print("\n--- TIENDA DE LA VILLA ---")
            print(f"Oro de {self.heroe.nombre} ({self.heroe.rol}): {self.heroe.oro} monedas")
            for numero, (item, precio, efecto) in enumerate(productos, 1):
                print(f"{numero}. {item.nombre} ({efecto}) - {precio} monedas")
            print(f"{salida}. Salir de la tienda")
            opcion = input(f"Ingrese una opcion (1-{salida}): ").strip()

            if opcion == str(salida):
                print("Gracias por tu visita a la tienda.")
                break
            if not opcion.isdigit() or not 1 <= int(opcion) < salida:
                print("Opcion invalida, intente de nuevo.")
                continue
            item, precio, efecto = productos[int(opcion) - 1]
            if self.heroe.oro < precio:
                print("No tienes suficiente oro.")
                continue
            self.heroe.oro -= precio
            self.heroe.inventario.append(item)
            if not item.consumible:
                item.aplicar_efecto(self.heroe)
            print(f"Compraste {item.nombre}!")

    def ver_inventario(self):
        print(f"\n--- INVENTARIO DE {self.heroe.nombre.upper()} ---")
        if not self.heroe.inventario:
            print("Tu mochila esta vacia.")
        else:
            for i, it in enumerate(self.heroe.inventario, 1):
                print(f" {i}. {it.nombre} ({it.tipo} - Valor: +{it.valor})")

    def usar_item(self):
        if usar_consumible(self.heroe):
            self.estadisticas.items_uso += 1

    def exp_mazmorra(self):
        if self.heroe is None or self.mazmorra is None:
            print("Primero crea un heroe y una mazmorra.")
            return
        if self.heroe.vida == 0 or self.mazmorra.completada:
            print("No se puede explorar con un heroe derrotado o una mazmorra completada.")
            return
        print("\n==============================================")
        print("||    INICIANDO EXPLORACION DE LA MAZMORRA! ||")
        print("==============================================")

        self.__estadisticas = Est_Partida()
        oro_inicial = self.heroe.oro
        usos_iniciales = self.heroe.items_usados
        res = "retirado"

        while not self.mazmorra.completada and self.heroe.vida > 0:
            print(f"\n--- ESTADO: {self.heroe.nombre} ({self.heroe.vida}/{self.heroe.vida_max} HP) | Oro: {self.heroe.oro} ---")
            print("1. Avanzar a la siguiente sala")
            print("2. Ver estado del heroe")
            print("3. Ver inventario")
            print("4. Usar consumible")
            print("5. Retirarse de la mazmorra")
            opc = input("Seleccione una opcion (1-5): ").strip()

            if opc == "1":
                vida_antes = self.heroe.vida
                oro_antes = self.heroe.oro

                res, nom_m, dano_m = self.mazmorra.expl_sala(self.heroe)
                if res == "fin":
                    break
                self.estadisticas.salas_exp += 1

                if res in ["victoria", "derrota", "huida"]:
                    vic_clase[self.heroe.rol]["jug"] += 1
                    if res == "victoria":
                        vic_clase[self.heroe.rol]["vic"] += 1

                danio_sala = max(dano_m, vida_antes - self.heroe.vida, 0)
                if danio_sala > 0:
                    self.estadisticas.add_dano_s(danio_sala, self.mazmorra.pos_actual)

                if nom_m != "":
                    self.estadisticas.add_monst(nom_m, dano_m)

                oro_ganado = max(0, self.heroe.oro - oro_antes)
                if res == "tesoro":
                    self.estadisticas.add_tesoro(oro_ganado)
                sala = self.mazmorra.salas[self.mazmorra.pos_actual - 1]
                self.estadisticas.registrar_sala(
                    sala, res, self.heroe.vida, oro_ganado, danio_sala, nom_m
                )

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
        self.estadisticas.items_uso = self.heroe.items_usados - usos_iniciales
        self.estadisticas.calc_report(self.heroe)

        if self.heroe.vida == 0:
            res = "derrota"
        self.__exploraciones.append({
            "heroe": self.heroe.nombre,
            "clase": self.heroe.rol,
            "resultado": res,
            "nivel": self.heroe.nivel,
            "estadisticas": self.estadisticas
        })
        self.heroe.partidas_jugadas += 1
        self.heroe.total_salas += self.estadisticas.salas_exp
        self.heroe.total_oro += self.estadisticas.oro_total
        if res == "salida":
            self.heroe.ultimo_resultado = "Victoria (Mazmorra superada)"
        elif res == "derrota" or self.heroe.vida <= 0:
            self.heroe.ultimo_resultado = "Derrotado en combate"
        else:
            self.heroe.ultimo_resultado = "Retirado con vida"


if __name__ == "__main__":
    juego = Partida()
    juego.menu()