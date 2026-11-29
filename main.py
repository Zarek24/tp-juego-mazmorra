import random
import os
import pandas as pd
import matplotlib.pyplot as plt
from abc import ABC, abstractmethod

vic_clase = {
    "Guerrero": {"jug": 0, "vic": 0},
    "Picaro": {"jug": 0, "vic": 0},
    "Mago": {"jug": 0, "vic": 0}
}


def pedir_opcion(opciones):
    for numero, texto in enumerate(opciones, 1):
        print(f"{numero}. {texto}")
    return input(f"Seleccione una opcion (1-{len(opciones)}): ").strip()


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
        self.__consumos = {}
        self.__partidas_jugadas = 0
        self.__victorias = 0
        self.__total_salas = 0
        self.__total_oro = 0
        self.__ultimo_resultado = "Pendiente de explorar"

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
        self.__consumos[item.nombre] = self.__consumos.get(item.nombre, 0) + 1
        return True

    def consumos_csv(self, ident):
        return [{"id_heroe": ident, "nombre": nombre, "cantidad": cantidad}
                for nombre, cantidad in self.__consumos.items()]

    def restaurar_consumos(self, filas):
        consumos = {}
        for fila in filas:
            nombre, cantidad = fila["nombre"], int(fila["cantidad"])
            if (nombre not in ("Pocion de vida", "Pocion de mana", "Elixir de fuerza")
                    or nombre in consumos or cantidad < 1):
                raise ValueError("Consumo guardado invalido.")
            consumos[nombre] = cantidad
        if sum(consumos.values()) > self.items_usados:
            raise ValueError("Los consumos superan el total de items usados.")
        self.__consumos = consumos

    @property
    def partidas_jugadas(self):
        return self.__partidas_jugadas


    @property
    def victorias(self):
        return self.__victorias

    @property
    def total_salas(self):
        return self.__total_salas


    @property
    def total_oro(self):
        return self.__total_oro


    @property
    def ultimo_resultado(self):
        return self.__ultimo_resultado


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

    def a_fila(self, ident):
        return {
            "id_heroe": ident, "nombre": self.nombre, "clase": self.rol,
            "vida": self.vida, "vida_max": self.vida_max,
            "ataque": self.ataque, "defensa": self.defensa, "oro": self.oro,
            "nivel": self.nivel, "exp": self.exp,
            "exp_necesaria": self.__exp_necesaria,
            "items_usados": self.__items_usados,
            "partidas_jugadas": self.partidas_jugadas,
            "total_salas": self.total_salas, "total_oro": self.total_oro,
            "ultimo_resultado": self.ultimo_resultado,
            "mana": 0, "mana_max": 0, "critico": 0, "victorias": self.victorias
        }

    def restaurar(self, fila):
        for campo in ("vida", "ataque", "defensa", "oro", "exp", "items_usados",
                      "partidas_jugadas", "total_salas", "total_oro"):
            if int(fila[campo]) < 0:
                raise ValueError("Estadisticas negativas en el heroe.")
        if int(fila["nivel"]) < 1 or int(fila["exp_necesaria"]) < 1:
            raise ValueError("Nivel o experiencia requerida invalidos.")
        if int(fila["vida_max"]) < 1 or not 0 <= int(fila["vida"]) <= int(fila["vida_max"]):
            raise ValueError("Vida guardada fuera de sus limites.")
        if not 0 <= int(fila.get("victorias", 0)) <= int(fila["partidas_jugadas"]):
            raise ValueError("Conteo de victorias invalido.")
        self.vida_max = int(fila["vida_max"])
        self.vida = int(fila["vida"])
        self.ataque = int(fila["ataque"])
        self.defensa = int(fila["defensa"])
        self.oro = int(fila["oro"])
        self.nivel = int(fila["nivel"])
        self.exp = int(fila["exp"])
        self.__exp_necesaria = int(fila["exp_necesaria"])
        self.__items_usados = int(fila["items_usados"])
        self.__consumos = {}
        self.__partidas_jugadas = int(fila["partidas_jugadas"])
        self.__victorias = int(fila.get("victorias", 0))
        self.__total_salas = int(fila["total_salas"])
        self.__total_oro = int(fila["total_oro"])
        self.__ultimo_resultado = fila["ultimo_resultado"]

    def registrar_fin(self, salas, oro, resultado):
        self.__partidas_jugadas += 1
        if resultado == "salida":
            self.__victorias += 1
        self.__total_salas += max(0, salas)
        self.__total_oro += max(0, oro)
        resultados = {"salida": "Victoria (Mazmorra superada)",
                      "derrota": "Derrotado en combate"}
        self.__ultimo_resultado = resultados.get(resultado, "Retirado con vida")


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

    def a_fila(self, ident):
        fila = super().a_fila(ident)
        fila["critico"] = self.critico
        return fila

    def restaurar(self, fila):
        super().restaurar(fila)
        if not 0 <= int(fila["critico"]) <= 100:
            raise ValueError("Probabilidad de critico invalida.")
        self.critico = int(fila["critico"])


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

    def a_fila(self, ident):
        fila = super().a_fila(ident)
        fila["mana"] = self.mana
        fila["mana_max"] = self.mana_max
        return fila

    def restaurar(self, fila):
        super().restaurar(fila)
        if not 0 <= int(fila["mana"]) <= int(fila["mana_max"]):
            raise ValueError("Mana guardado fuera de sus limites.")
        self.mana_max = int(fila["mana_max"])
        self.mana = int(fila["mana"])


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

    def tabla_ranking(self):
        filas = [{"id_heroe": ident, "heroe": h.nombre, "clase": h.rol,
                  "victorias": h.victorias, "nivel": h.nivel, "oro_acumulado": h.total_oro}
                 for ident, h in enumerate(self.heroes, 1)]
        tabla = pd.DataFrame(filas, columns=["id_heroe", "heroe", "clase", "victorias",
                                            "nivel", "oro_acumulado"])
        tabla = tabla.sort_values(["victorias", "nivel", "oro_acumulado"],
                                  ascending=False, kind="stable").reset_index(drop=True)
        tabla.insert(0, "puesto", range(1, len(tabla) + 1))
        return tabla

    def ver_ranking(self):
        print("\n--- RANKING DE HEROES DEL GUARDADO ACTUAL ---")
        print("Orden: victorias de mazmorra, nivel y oro acumulado (de mayor a menor).")
        print("Los empates conservan el orden de registro. La columna ID distingue homonimos.")
        tabla = self.tabla_ranking()
        print("No hay heroes registrados." if tabla.empty else tabla.to_string(index=False))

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


class Sala(ABC):
    def __init__(self, num, tipo, dif):
        if type(num) != int or num < 1:
            raise ValueError("Numero de sala invalido.")
        if tipo not in ("pendiente", "descanso", "trampa", "tesoro", "monstruo", "salida"):
            raise ValueError("Tipo de sala invalido.")
        dificultades = (0,) if tipo == "salida" else (1, 2, 3)
        if type(dif) != int or dif not in dificultades:
            raise ValueError("Dificultad de sala invalida.")
        self.__num = num
        self.__tipo = tipo
        self.__dif = dif
        self.__visitada = False

    @property
    def num(self):
        return self.__num

    @property
    def tipo(self):
        return self.__tipo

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

    @abstractmethod
    def aplicar_efecto(self, heroe, eventos=None):
        pass


class SalaDescanso(Sala):
    def __init__(self, num, dif):
        super().__init__(num, "descanso", dif)

    def aplicar_efecto(self, heroe, eventos=None):
        print("\nSala de descanso. El lugar resulta ser seguro y decides descansar.")

        vida_rec = random.randint(10, 20)
        vida_ant = heroe.vida
        heroe.vida += vida_rec
        vida_real = heroe.vida - vida_ant

        print(f"\nRecuperaste {vida_real} puntos de vida.")
        print(f"Vida actual: {heroe.vida}/{heroe.vida_max}")

        heroe.recuperar_mana()
        return "descanso", "", 0


class SalaTrampa(Sala):
    def __init__(self, num, dif):
        super().__init__(num, "trampa", dif)

    def aplicar_efecto(self, heroe, eventos=None):
        print("\nCaiste en una trampa.")

        danio = random.randint(5, 10) * self.dif
        vida_ant = heroe.vida
        heroe.vida -= danio
        danio = vida_ant - heroe.vida

        print(f"\nPierdes {danio} puntos de vida.")
        print(f"Vida actual: {heroe.vida}/{heroe.vida_max}")

        if heroe.vida == 0:
            print("\nEl heroe ha sido derrotado.")
        return "trampa", "", danio


class SalaTesoro(Sala):
    def __init__(self, num, dif):
        super().__init__(num, "tesoro", dif)

    def aplicar_efecto(self, heroe, eventos=None):
        print("\nEncontraste un tesoro.")

        oro_gan = random.randint(10, 30) * self.dif
        heroe.oro += oro_gan

        print(f"\nObtienes {oro_gan} monedas de oro.")
        print(f"Oro actual: {heroe.oro}")

        if random.randint(1, 100) <= 50:
            pocion = PocionVida()
            heroe.inventario.append(pocion)

            print(f"[BOTIN] Ademas encontraste una '{pocion.nombre}' en el cofre!")
        return "tesoro", "", 0


class SalaMonstruo(Sala):
    def __init__(self, num, dif):
        super().__init__(num, "monstruo", dif)

    def aplicar_efecto(self, heroe, eventos=None):
        print("\nAparece un monstruo de las sombras.")
        print(f"\nDificultad del enemigo: {self.dif}")

        monstruo = generarMonstruo(self.dif)
        return iniciarcombate(heroe, monstruo, eventos, self.num)


class SalaSalida(Sala):
    def __init__(self, num, dif=0):
        super().__init__(num, "salida", dif)

    def aplicar_efecto(self, heroe, eventos=None):
        print("\nDespues de un largo recorrido, observas una enorme puerta iluminada.")
        print("Mazmorra completada.")
        return "salida", "", 0


class SalaPendiente(Sala):
    def __init__(self, num, dif):
        super().__init__(num, "pendiente", dif)

    def aplicar_efecto(self, heroe, eventos=None):
        raise ValueError("Primero elige un camino para descubrir la sala.")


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

    def crear_sala(self, num, tipo, dif):
        clases = {"pendiente": SalaPendiente, "descanso": SalaDescanso,
                  "trampa": SalaTrampa, "tesoro": SalaTesoro,
                  "monstruo": SalaMonstruo, "salida": SalaSalida}
        if tipo not in clases:
            raise ValueError("Tipo de sala invalido.")
        return clases[tipo](num, dif)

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

            nueva_sala = self.crear_sala(i, "pendiente", dif)
            self.__salas.append(nueva_sala)

        salida = self.crear_sala(self.__num_salas, "salida", 0)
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


    def expl_sala(self, heroe, eventos=None):
        if heroe.vida == 0:
            print("El heroe ha sido derrotado y no puede explorar.")
            return "fin", "", 0
        sala = self.prox_sala()
        if sala is None:
            return "fin", "", 0
        print(f"\nSala {sala.num} de {self.num_salas}")
        if isinstance(sala, SalaPendiente):
            print(f"\nDificultad de la zona: {sala.dif}")
            tipo = self.elegir_camino()
            sala = self.crear_sala(sala.num, tipo, sala.dif)
            self.__salas[self.pos_actual - 1] = sala
            print("\nHas elegido continuar por ese camino.")
        sala.visitada = True
        resultado = sala.aplicar_efecto(heroe, eventos)
        if resultado[0] == "salida":
            self.completada = True
        return resultado

    def datos_csv(self, ident):
        salas = []
        for sala in self.__salas:
            salas.append({"id_mazmorra": ident, "num": sala.num,
                          "tipo": sala.tipo, "dif": sala.dif,
                          "visitada": int(sala.visitada)})
        rutas = []
        for orden, ruta in enumerate(self.__rutas):
            fila = {"id_mazmorra": ident, "orden": orden}
            for campo in ("der", "izq", "der1", "der2", "izq1", "izq2"):
                fila[campo] = ruta[campo]
            rutas.append(fila)
        return {
            "mazmorras": [{"id_mazmorra": ident, "num_salas": self.num_salas,
                           "pos_actual": self.pos_actual,
                           "completada": int(self.completada)}],
            "salas": salas, "rutas": rutas
        }

    def restaurar(self, fila, salas, rutas):
        if len(salas) != self.num_salas:
            raise ValueError("Cantidad de salas guardadas incorrecta.")
        nuevas = []
        for numero, dato in enumerate(salas, 1):
            if int(dato["num"]) != numero or int(dato["visitada"]) not in (0, 1):
                raise ValueError("Numero o visita de sala invalido.")
            if int(dato["dif"]) not in (0, 1, 2, 3):
                raise ValueError("Dificultad de sala invalida.")
            if numero == self.num_salas and dato["tipo"] != "salida":
                raise ValueError("Falta la salida de la mazmorra.")
            if numero != self.num_salas and dato["tipo"] == "salida":
                raise ValueError("La salida debe ser la ultima sala.")
            sala = self.crear_sala(numero, dato["tipo"], int(dato["dif"]))
            sala.visitada = bool(int(dato["visitada"]))
            if sala.visitada and isinstance(sala, SalaPendiente):
                raise ValueError("Una sala visitada no puede estar pendiente.")
            nuevas.append(sala)
        nuevas_rutas = []
        for orden, dato in enumerate(rutas):
            if int(dato["orden"]) != orden:
                raise ValueError("Orden de rutas invalido.")
            ruta = {}
            for campo in ("der", "izq", "der1", "der2", "izq1", "izq2"):
                ruta[campo] = dato[campo]
            for campo in ("der1", "der2", "izq1", "izq2"):
                if ruta[campo] not in ("descanso", "trampa", "tesoro", "monstruo"):
                    raise ValueError("Evento de ruta invalido.")
            nuevas_rutas.append(ruta)
        pos = int(fila["pos_actual"])
        completa = int(fila["completada"])
        if not 0 <= pos <= self.num_salas or completa not in (0, 1):
            raise ValueError("Progreso de mazmorra invalido.")
        if completa and pos != self.num_salas:
            raise ValueError("La mazmorra completada debe estar en la salida.")
        for sala in nuevas:
            if sala.visitada != (sala.num <= pos):
                raise ValueError("Las visitas no coinciden con el progreso.")
        self.__salas = nuevas
        self.__rutas = nuevas_rutas
        self.pos_actual = pos
        self.completada = bool(completa)


class Monstruo(ABC):
    def __init__(self, nombre, vida, ataque, defensa, oro, exp, nivel=0):
        self.__nombre = nombre
        self.__vida_max = max(1, vida + nivel * 10)
        self.vida = vida + nivel * 10
        self.__ataque = max(0, ataque + nivel * 3)
        self.__defensa = max(0, defensa + int(nivel * 1.5))
        self.__oro = max(0, oro + int(nivel * 1.5))
        self.__exp = max(0, exp + int(nivel * 1.5))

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

    def golpear(self, heroe, multiplicador):
        danio = max(1, self.ataque * multiplicador - heroe.defensa)
        heroe.vida -= danio
        print(f"{self.nombre} infligio {danio} de dano")

class Gato(Monstruo):
    def __init__(self, nivel):
        super().__init__("El Gato", 15, 7, 15, 5, 50, nivel)

    def habilidad_especial(self, heroe):
        print("El Gato utiliza ARAÑAZO!")
        self.golpear(heroe, 2)


class Payaso(Monstruo):
    def __init__(self, nivel):
        super().__init__("Payaso", 20, 25, 20, 80, 10, nivel)

    def habilidad_especial(self, heroe):
        print("Payaso utiliza el GLOBO ROJO!")
        self.golpear(heroe, 4)


class Zombies(Monstruo):
    def __init__(self, nivel):
        super().__init__("Zombies", 30, 15, 5, 20, 15, nivel)

    def habilidad_especial(self, heroe):
        print("Los zombies atacaron en masa!")
        self.golpear(heroe, 3)


class Leviatan(Monstruo):
    def __init__(self, nivel):
        super().__init__("Leviatan", 100, 50, 10, 100, 50, nivel)

    def habilidad_especial(self, heroe):
        print("Leviatan te muerde y te lleva a lo profundo del mar peruano!")
        self.golpear(heroe, 2)


def generarMonstruo(nivel_mazmorra):
    azar = random.randint(1, 100)
    if azar <= 35:
        return Gato(nivel_mazmorra)
    elif azar <= 70:
        return Payaso(nivel_mazmorra)
    elif azar <= 95:
        return Zombies(nivel_mazmorra)
    return Leviatan(nivel_mazmorra)


class Evento:
    def __init__(self, sala, turno, actor, accion, vida_heroe, vida_monstruo,
                 danio=0, curacion=0, mana=0, resultado="en_curso", detalle=""):
        if type(sala) != int or sala < 1 or type(turno) != int or turno < 1:
            raise ValueError("Sala o turno de evento invalido.")
        for valor in (vida_heroe, vida_monstruo, danio, curacion, mana):
            if type(valor) != int or valor < 0:
                raise ValueError("Estadistica de evento invalida.")
        if actor not in ("heroe", "monstruo", "sistema"):
            raise ValueError("Actor de evento invalido.")
        acciones = {"sistema": ("inicio", "recompensa"),
                    "heroe": ("ataque", "habilidad", "consumible", "huida", "invalida"),
                    "monstruo": ("ataque", "habilidad")}
        if accion not in acciones[actor]:
            raise ValueError("Accion de evento invalida.")
        if resultado not in ("en_curso", "victoria", "derrota", "huida", "fallo", "cancelado", "sin_efecto"):
            raise ValueError("Resultado de evento invalido.")
        if ((resultado == "derrota" and vida_heroe != 0)
                or (resultado == "victoria" and vida_monstruo != 0)):
            raise ValueError("El resultado no coincide con la vida restante.")
        if not isinstance(detalle, str):
            raise ValueError("Detalle de evento invalido.")
        self.__sala = sala
        self.__turno = turno
        self.__actor = actor
        self.__accion = accion
        self.__vida_heroe = vida_heroe
        self.__vida_monstruo = vida_monstruo
        self.__danio = danio
        self.__curacion = curacion
        self.__mana = mana
        self.__resultado = resultado
        self.__detalle = detalle

    @property
    def sala(self):
        return self.__sala

    @property
    def turno(self):
        return self.__turno

    def a_fila(self):
        return {"sala": self.__sala, "turno": self.__turno, "actor": self.__actor,
                "accion": self.__accion, "vida_heroe": self.__vida_heroe,
                "vida_monstruo": self.__vida_monstruo, "danio": self.__danio,
                "curacion": self.__curacion, "mana": self.__mana,
                "resultado": self.__resultado, "detalle": self.__detalle}

    def mostrar(self):
        print(f"Sala {self.__sala} | Turno {self.__turno} | {self.__actor}: {self.__accion} | "
              f"Danio: {self.__danio} | Curacion: {self.__curacion} | "
              f"HP heroe/enemigo: {self.__vida_heroe}/{self.__vida_monstruo} | "
              f"MP: {self.__mana} | {self.__resultado} | {self.__detalle}")


def registrar_evento(eventos, sala, turno, actor, accion, heroe, monstruo,
                     danio=0, curacion=0, resultado="en_curso", detalle=""):
    if eventos is not None:
        eventos.append(Evento(sala, turno, actor, accion, heroe.vida, monstruo.vida,
                              danio, curacion, heroe.a_fila(0)["mana"], resultado, detalle))


def iniciarcombate(heroe, monstruo, eventos=None, sala=0):
    print(f"COMBATE INICIADO! {heroe.nombre} VS {monstruo.nombre} ({monstruo.vida} HP)")
    dano_rec = 0
    turno = 1
    registrar_evento(eventos, sala, turno, "sistema", "inicio", heroe, monstruo,
                     detalle=heroe.nombre + " vs " + monstruo.nombre)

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
        vida_antes, enemigo_antes = heroe.vida, monstruo.vida
        inventario = list(heroe.inventario)
        accion_reg = "invalida"
        resultado_reg = "en_curso"
        detalle = "Opcion " + opcion

        if opcion == "1":
            accion_reg, detalle = "ataque", "Atacar"
            heroe.atacar(monstruo)
        elif opcion in especiales:
            nombre, accion = especiales[opcion]
            accion_reg, detalle = "habilidad", nombre
            efecto = accion(monstruo)
            if not efecto:
                resultado_reg = "sin_efecto"
        elif opcion == "3":
            accion_reg = "consumible"
            if not usar_consumible(heroe):
                registrar_evento(eventos, sala, turno, "heroe", accion_reg, heroe, monstruo,
                                 resultado="cancelado", detalle="No se consumio ningun objeto")
                continue
            usados = [item for item in inventario if item not in heroe.inventario]
            detalle = usados[0].nombre
        elif opcion == "4":
            accion_reg, detalle = "huida", "Intentar huir"
            if random.randint(1, 100) <= 20:
                print("Lograste huir del combate exitosamente.")
                registrar_evento(eventos, sala, turno, "heroe", accion_reg, heroe, monstruo,
                                 resultado="huida", detalle=detalle)
                return "huida", monstruo.nombre, dano_rec
            resultado_reg = "fallo"
            print("NO LOGRASTE HUIR DEL COMBATE!!")
        else:
            print("Dato incorrecto. Pierdes turno")

        if monstruo.vida <= 0:
            resultado_reg = "victoria"
        registrar_evento(eventos, sala, turno, "heroe", accion_reg, heroe, monstruo,
                         max(0, enemigo_antes - monstruo.vida), max(0, heroe.vida - vida_antes),
                         resultado_reg, detalle)

        if monstruo.vida <= 0:
            vida_antes = heroe.vida
            recompensa = f"Oro: {monstruo.oro}; EXP: {monstruo.exp}"
            print(f"\nHas derrotado a {monstruo.nombre}!")
            heroe.oro += int(monstruo.oro)
            heroe.ganar_exp(int(monstruo.exp))
            print(f"Recompensas obtenidas: +{int(monstruo.oro)} de oro, +{int(monstruo.exp)} de experiencia.")
            heroe.recuperar_mana()
            if random.randint(1, 100) <= 35:
                botin = PocionVida()
                heroe.inventario.append(botin)
                print(f"[BOTIN] {monstruo.nombre} dejo caer una '{botin.nombre}'!")
                recompensa += "; Botin: " + botin.nombre
            registrar_evento(eventos, sala, turno, "sistema", "recompensa", heroe, monstruo,
                             curacion=max(0, heroe.vida - vida_antes), resultado="victoria",
                             detalle=recompensa)
            return "victoria", monstruo.nombre, dano_rec

        print(f"\n--- Turno del monstruo {monstruo.nombre} ---")

        vida_anterior = heroe.vida
        accion_reg = "ataque"
        if random.randint(1, 100) <= 15:
            accion_reg = "habilidad"
            monstruo.habilidad_especial(heroe)
        else:
            danio_monstruo = max(1, monstruo.ataque - heroe.defensa)
            heroe.vida -= danio_monstruo
            print(f"{monstruo.nombre} te ha atacado y te infligio {vida_anterior - heroe.vida} de danio.")

        dano_rec += vida_anterior - heroe.vida
        registrar_evento(eventos, sala, turno, "monstruo", accion_reg, heroe, monstruo,
                         danio=vida_anterior - heroe.vida,
                         resultado="derrota" if heroe.vida == 0 else "en_curso",
                         detalle=monstruo.nombre)
        print(f"Tu HP actual: {heroe.vida}")
        print(f"Tu defensa: {heroe.defensa}")

        if heroe.vida <= 0:
            print(f"\n{heroe.nombre} ha caido en combate por {monstruo.nombre}... DERROTA!")
            return "derrota", monstruo.nombre, dano_rec
        turno += 1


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

    def a_fila(self):
        return {"salas_exp": self.salas_exp, "oro_total": self.oro_total,
                "items_uso": self.items_uso, "max_dano_s": self.__max_dano_s,
                "sala_max_dano": self.__sala_max_dano,
                "max_tesoro": self.__max_tesoro,
                "monst_dificil": self.__monst_dificil,
                "max_dano_m": self.__max_dano_m}

    def restaurar(self, fila, eventos):
        for campo in ("salas_exp", "oro_total", "items_uso", "max_dano_s",
                      "sala_max_dano", "max_tesoro", "max_dano_m"):
            if int(fila[campo]) < 0:
                raise ValueError("Estadisticas guardadas invalidas.")
        if int(fila["salas_exp"]) != len(eventos):
            raise ValueError("El historial no coincide con las salas exploradas.")
        historial = []
        for dato in eventos:
            if int(dato["sala"]) < 1 or dato["tipo"] not in ("descanso", "trampa", "tesoro", "monstruo", "salida"):
                raise ValueError("Evento guardado invalido.")
            for campo in ("vida_final", "oro_ganado", "danio"):
                if int(dato[campo]) < 0:
                    raise ValueError("Valores negativos en el historial.")
            historial.append({"sala": int(dato["sala"]), "tipo": dato["tipo"],
                              "resultado": dato["resultado"],
                              "vida_final": int(dato["vida_final"]),
                              "oro_ganado": int(dato["oro_ganado"]),
                              "danio": int(dato["danio"]),
                              "monstruo": dato["monstruo"]})
        self.salas_exp = int(fila["salas_exp"])
        self.oro_total = int(fila["oro_total"])
        self.items_uso = int(fila["items_uso"])
        self.__max_dano_s = int(fila["max_dano_s"])
        self.__sala_max_dano = int(fila["sala_max_dano"])
        self.__max_tesoro = int(fila["max_tesoro"])
        self.__monst_dificil = fila["monst_dificil"]
        self.__max_dano_m = int(fila["max_dano_m"])
        self.__historial = historial


class PersistenciaCSV:
    def __init__(self, carpeta="."):
        self.__carpeta = carpeta
        self.__columnas = {
            "heroes": ["id_heroe", "nombre", "clase", "vida", "vida_max", "ataque",
                       "defensa", "oro", "nivel", "exp", "exp_necesaria", "items_usados",
                       "partidas_jugadas", "total_salas", "total_oro", "ultimo_resultado",
                       "mana", "mana_max", "critico", "victorias"],
            "consumos": ["id_heroe", "nombre", "cantidad"],
            "items": ["id_heroe", "nombre", "tipo", "valor", "consumible"],
            "mazmorras": ["id_mazmorra", "num_salas", "pos_actual", "completada"],
            "salas": ["id_mazmorra", "num", "tipo", "dif", "visitada"],
            "rutas": ["id_mazmorra", "orden", "der", "izq", "der1", "der2", "izq1", "izq2"],
            "partidas": ["id_partida", "heroe", "clase", "resultado", "nivel", "id_mazmorra",
                         "salas_exp", "oro_total", "items_uso", "max_dano_s", "sala_max_dano",
                         "max_tesoro", "monst_dificil", "max_dano_m"],
            "eventos": ["id_partida", "sala", "tipo", "resultado", "vida_final",
                        "oro_ganado", "danio", "monstruo"],
            "combates": ["id_partida", "orden", "sala", "turno", "actor", "accion",
                         "vida_heroe", "vida_monstruo", "danio", "curacion", "mana", "resultado", "detalle"],
            "clases": ["clase", "jug", "vic"],
            "control": ["id_heroe", "id_mazmorra", "dificultad", "en_curso",
                        "oro_inicial", "usos_iniciales"]
        }

    @property
    def carpeta(self):
        return self.__carpeta

    @property
    def archivos(self):
        return tuple(self.__columnas)

    def guardar(self, datos):
        os.makedirs(self.__carpeta, exist_ok=True)
        for nombre in self.__columnas:
            tabla = pd.DataFrame(datos[nombre], columns=self.__columnas[nombre])
            tabla.to_csv(self.__carpeta + "/" + nombre + ".csv", index=False)

    def leer(self, nombre):
        tabla = pd.read_csv(self.__carpeta + "/" + nombre + ".csv",
                            dtype=str, keep_default_na=False)
        columnas = self.__columnas[nombre]
        anterior = nombre == "heroes" and list(tabla.columns) == columnas[:-1]
        if list(tabla.columns) != columnas and not anterior:
            raise ValueError("Columnas incorrectas en " + nombre + ".csv")
        filas = []
        for indice in tabla.index:
            fila = {}
            for columna in tabla.columns:
                fila[columna] = tabla.loc[indice, columna]
            filas.append(fila)
        return filas

    def cargar(self):
        try:
            control = self.leer("control")
        except FileNotFoundError:
            return None
        if len(control) != 1:
            raise ValueError("El archivo control.csv debe tener una fila.")
        datos = {"control": control}
        for nombre in self.__columnas:
            if nombre != "control":
                if nombre in ("consumos", "combates") and not os.path.isfile(self.carpeta + "/" + nombre + ".csv"):
                    datos[nombre] = []
                else:
                    datos[nombre] = self.leer(nombre)
        return datos

class Partida:
    def __init__(self, carpeta=None, raiz="saves"):
        self.__heroe = None
        self.__mazmorra = None
        self.__dificultad = ""
        self.__estadisticas = Est_Partida()
        self.__eventos = []
        self.__gestor = GestionHeroes()
        self.__exploraciones = []
        self.__raiz_saves = raiz
        self.__archivos = PersistenciaCSV(carpeta if carpeta is not None else raiz + "/partida1")
        self.__en_curso = False
        self.__oro_inicial = 0
        self.__usos_iniciales = 0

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

    @property
    def eventos(self):
        return tuple(self.__eventos)

    @property
    def carpeta_guardado(self):
        return self.__archivos.carpeta

    def nuevo_guardado(self):
        numero = 1
        while os.path.exists(self.__raiz_saves + "/partida" + str(numero)):
            numero += 1
        self.__archivos = PersistenciaCSV(self.__raiz_saves + "/partida" + str(numero))

    def guardar_como(self):
        if not self.gestor.heroes and not self.exploraciones and self.mazmorra is None:
            print("No hay una partida para guardar. Elige Jugar o carga una existente.")
            return False
        actual = os.path.basename(self.carpeta_guardado) or "partida1"
        nombre = input(f"Nombre del guardado (Enter: {actual}): ").strip()
        if not nombre:
            nombre = actual
        if nombre.startswith("_respaldo"):
            print("Ese nombre esta reservado para respaldos.")
            return False
        for caracter in nombre:
            if not caracter.isalnum() and caracter not in "_-":
                print("Usa letras, numeros, guion o guion bajo para el nombre.")
                return False
        destino = self.__raiz_saves + "/" + nombre
        if destino != self.carpeta_guardado and os.path.exists(destino):
            respuesta = input("Ese guardado ya existe. Sobrescribir? (s/n): ").strip().lower()
            if respuesta != "s":
                print("Guardado cancelado.")
                return False
        anterior = self.__archivos
        self.__archivos = PersistenciaCSV(destino)
        if self.guardar():
            return True
        self.__archivos = anterior
        return False

    def elegir_carga(self):
        if not os.path.isdir(self.__raiz_saves):
            print("No hay partidas guardadas todavia.")
            return False
        nombres = []
        for nombre in sorted(os.listdir(self.__raiz_saves)):
            carpeta = self.__raiz_saves + "/" + nombre
            if (not nombre.startswith("_respaldo") and os.path.isdir(carpeta)
                    and os.path.isfile(carpeta + "/control.csv")):
                nombres.append(nombre)
        if not nombres:
            print("No hay partidas guardadas todavia.")
            return False
        print("\n--- PARTIDAS GUARDADAS ---")
        for numero, nombre in enumerate(nombres, 1):
            print(f"{numero}. {nombre}")
        print("0. Cancelar")
        opcion = input("Selecciona una partida: ").strip()
        if opcion == "0":
            return False
        if not opcion.isdigit() or not 1 <= int(opcion) <= len(nombres):
            print("Opcion invalida.")
            return False
        if self.__en_curso:
            respuesta = input("Cargar reemplazara el progreso actual. Continuar? (s/n): ").strip().lower()
            if respuesta != "s":
                return False
        anterior = self.__archivos
        self.__archivos = PersistenciaCSV(self.__raiz_saves + "/" + nombres[int(opcion) - 1])
        if self.cargar():
            return True
        self.__archivos = anterior
        return False

    def migrar_antiguo(self, carpeta="."):
        destino = self.__raiz_saves + "/partida1"
        if (not os.path.isfile(carpeta + "/control.csv")
                or os.path.exists(destino + "/control.csv")):
            return False
        anterior = self.__archivos
        antiguo = PersistenciaCSV(carpeta)
        self.__archivos = antiguo
        if not self.cargar():
            self.__archivos = anterior
            return False
        self.__archivos = PersistenciaCSV(destino)
        if not self.guardar():
            self.__archivos = antiguo
            return False
        respaldo = self.__raiz_saves + "/_respaldo_anterior"
        numero = 1
        while os.path.exists(respaldo):
            respaldo = self.__raiz_saves + "/_respaldo_anterior" + str(numero)
            numero += 1
        try:
            os.makedirs(respaldo)
            for nombre in antiguo.archivos:
                if not os.path.isfile(carpeta + "/" + nombre + ".csv"):
                    continue
                os.rename(carpeta + "/" + nombre + ".csv", respaldo + "/" + nombre + ".csv")
        except OSError:
            print("La partida se copio, pero no se pudieron mover todos los CSV originales al respaldo.")
        print("Guardado anterior migrado a " + destino)
        return True

    def reporte_actual(self, resultado):
        return {"heroe": self.heroe.nombre if self.heroe is not None else "",
                "clase": self.heroe.rol if self.heroe is not None else "",
                "resultado": resultado,
                "nivel": self.heroe.nivel if self.heroe is not None else 0,
                "estadisticas": self.estadisticas, "mazmorra": self.mazmorra, "eventos": self.__eventos}

    def guardar(self):
        if self.__en_curso:
            self.estadisticas.oro_total = max(0, self.heroe.oro - self.__oro_inicial)
            self.estadisticas.items_uso = self.heroe.items_usados - self.__usos_iniciales
        datos = {"heroes": [], "items": [], "mazmorras": [], "salas": [],
                 "rutas": [], "partidas": [], "eventos": [], "clases": [], "consumos": [], "combates": []}
        id_heroe = 0
        for ident, heroe in enumerate(self.gestor.heroes, 1):
            datos["heroes"].append(heroe.a_fila(ident))
            datos["consumos"].extend(heroe.consumos_csv(ident))
            if heroe is self.heroe:
                id_heroe = ident
            for item in heroe.inventario:
                datos["items"].append({"id_heroe": ident, "nombre": item.nombre,
                                       "tipo": item.tipo, "valor": item.valor,
                                       "consumible": int(item.consumible)})
        mazmorras = []
        for exploracion in self.exploraciones:
            mazmorra = exploracion["mazmorra"]
            if mazmorra not in mazmorras:
                mazmorras.append(mazmorra)
        if self.mazmorra is not None and self.mazmorra not in mazmorras:
            mazmorras.append(self.mazmorra)
        for ident, mazmorra in enumerate(mazmorras, 1):
            filas = mazmorra.datos_csv(ident)
            for nombre in ("mazmorras", "salas", "rutas"):
                datos[nombre].extend(filas[nombre])
        id_mazmorra = mazmorras.index(self.mazmorra) + 1 if self.mazmorra is not None else 0
        reportes = [self.reporte_actual("actual")] + self.exploraciones
        for ident, reporte in enumerate(reportes):
            mazmorra = reporte["mazmorra"]
            fila = {"id_partida": ident, "heroe": reporte["heroe"],
                    "clase": reporte["clase"], "resultado": reporte["resultado"],
                    "nivel": reporte["nivel"],
                    "id_mazmorra": mazmorras.index(mazmorra) + 1 if mazmorra is not None else 0}
            fila.update(reporte["estadisticas"].a_fila())
            datos["partidas"].append(fila)
            for evento in reporte["estadisticas"].historial:
                registro = {"id_partida": ident}
                registro.update(evento)
                datos["eventos"].append(registro)
            for orden, evento in enumerate(reporte.get("eventos", []), 1):
                registro = {"id_partida": ident, "orden": orden}
                registro.update(evento.a_fila())
                datos["combates"].append(registro)
        for clase in vic_clase:
            datos["clases"].append({"clase": clase, "jug": vic_clase[clase]["jug"],
                                    "vic": vic_clase[clase]["vic"]})
        datos["control"] = [{"id_heroe": id_heroe, "id_mazmorra": id_mazmorra,
                             "dificultad": self.__dificultad,
                             "en_curso": int(self.__en_curso),
                             "oro_inicial": self.__oro_inicial,
                             "usos_iniciales": self.__usos_iniciales}]
        try:
            self.__archivos.guardar(datos)
        except OSError:
            print("No se pudieron guardar los CSV. Revisa la carpeta y sus permisos.")
            return False
        print("Partida e historial guardados en " + self.carpeta_guardado)
        return True

    def cargar(self):
        try:
            datos = self.__archivos.cargar()
            if datos is None:
                print("No hay una partida guardada todavia.")
                return False
            self.restaurar(datos)
        except (OSError, ValueError, KeyError):
            print("No se cargo la partida: faltan archivos o contienen datos invalidos.")
            return False
        print("Partida e historial cargados desde CSV.")
        return True

    def restaurar(self, datos):
        heroes = {}
        tipos = {"Guerrero": Guerrero, "Picaro": Picaro, "Mago": Mago}
        gestor = GestionHeroes()
        for fila in datos["heroes"]:
            ident = int(fila["id_heroe"])
            if ident < 1 or ident in heroes:
                raise ValueError("Identificador de heroe invalido.")
            heroe = tipos[fila["clase"]](fila["nombre"])
            if "victorias" not in fila:
                fila = fila.copy()
                iguales = [f for f in datos["heroes"]
                           if (f["nombre"], f["clase"]) == (fila["nombre"], fila["clase"])]
                historial = [f for f in datos["partidas"] if int(f["id_partida"]) > 0
                             and (f["heroe"], f["clase"]) == (fila["nombre"], fila["clase"])]
                if len(iguales) == 1 and len(historial) == int(fila["partidas_jugadas"]):
                    fila["victorias"] = sum(f["resultado"] == "salida" for f in historial)
                else:
                    fila["victorias"] = 0
                    print("Guardado antiguo: no se pueden atribuir las victorias previas de "
                          + fila["nombre"] + "; se contaran las nuevas.")
            heroe.restaurar(fila)
            heroes[ident] = heroe
            gestor.agregar_heroe(heroe)
        for fila in datos.get("consumos", []):
            if int(fila["id_heroe"]) not in heroes:
                raise ValueError("Consumo de heroe inexistente.")
        for ident, heroe in heroes.items():
            heroe.restaurar_consumos([f for f in datos.get("consumos", [])
                                     if int(f["id_heroe"]) == ident])
        for fila in datos["items"]:
            if fila["tipo"] == "arma":
                item = Arma(fila["nombre"])
            elif fila["tipo"] == "armadura":
                item = Armadura(fila["nombre"])
            elif fila["nombre"] == "Pocion de vida":
                item = PocionVida()
            elif fila["nombre"] == "Pocion de mana":
                item = PocionMana()
            elif fila["nombre"] == "Elixir de fuerza":
                item = ElixirFuerza()
            else:
                raise ValueError("Objeto guardado desconocido.")
            if (item.tipo != fila["tipo"] or item.valor != int(fila["valor"])
                    or int(item.consumible) != int(fila["consumible"])):
                raise ValueError("Datos de objeto invalidos.")
            heroes[int(fila["id_heroe"])].inventario.append(item)
        mazmorras = {}
        for fila in datos["mazmorras"]:
            ident = int(fila["id_mazmorra"])
            if ident < 1 or ident in mazmorras:
                raise ValueError("Identificador de mazmorra invalido.")
            mazmorra = Mazmorra(int(fila["num_salas"]))
            salas = [f for f in datos["salas"] if int(f["id_mazmorra"]) == ident]
            rutas = [f for f in datos["rutas"] if int(f["id_mazmorra"]) == ident]
            mazmorra.restaurar(fila, salas, rutas)
            mazmorras[ident] = mazmorra
        for nombre in ("salas", "rutas"):
            for fila in datos[nombre]:
                if int(fila["id_mazmorra"]) not in mazmorras:
                    raise ValueError("Referencia a mazmorra inexistente.")
        estadisticas = None
        exploraciones = []
        ids_partidas = []
        eventos_actuales = []
        for fila in datos["partidas"]:
            ident = int(fila["id_partida"])
            if ident < 0 or ident in ids_partidas:
                raise ValueError("Identificador de partida invalido.")
            ids_partidas.append(ident)
            eventos = [f for f in datos["eventos"] if int(f["id_partida"]) == ident]
            reporte = Est_Partida()
            reporte.restaurar(fila, eventos)
            id_mazmorra = int(fila["id_mazmorra"])
            mazmorra = mazmorras[id_mazmorra] if id_mazmorra else None
            acciones = []
            anterior = (0, 0)
            registros = [f for f in datos.get("combates", []) if int(f["id_partida"]) == ident]
            salas_combate = [e["sala"] for e in reporte.historial if e["tipo"] == "monstruo"]
            for orden, dato in enumerate(registros, 1):
                if int(dato["orden"]) != orden:
                    raise ValueError("Orden de eventos de combate invalido.")
                evento = Evento(int(dato["sala"]), int(dato["turno"]), dato["actor"],
                                dato["accion"], int(dato["vida_heroe"]), int(dato["vida_monstruo"]),
                                int(dato["danio"]), int(dato["curacion"]), int(dato["mana"]),
                                dato["resultado"], dato["detalle"])
                if (mazmorra is None or evento.sala > mazmorra.pos_actual
                        or mazmorra.salas[evento.sala - 1].tipo != "monstruo"
                        or evento.sala not in salas_combate
                        or (evento.sala, evento.turno) < anterior):
                    raise ValueError("Referencia o secuencia de combate invalida.")
                anterior = evento.sala, evento.turno
                acciones.append(evento)
            if ident == 0:
                estadisticas = reporte
                eventos_actuales = acciones
            else:
                if (fila["resultado"] not in ("salida", "derrota", "retirado") or mazmorra is None
                        or fila["clase"] not in tipos or int(fila["nivel"]) < 1):
                    raise ValueError("Resultado de exploracion invalido.")
                exploraciones.append({"heroe": fila["heroe"], "clase": fila["clase"],
                                       "resultado": fila["resultado"], "nivel": int(fila["nivel"]),
                                       "estadisticas": reporte, "mazmorra": mazmorra, "eventos": acciones})
        if estadisticas is None:
            raise ValueError("Falta el reporte de la partida actual.")
        for fila in datos["eventos"]:
            if int(fila["id_partida"]) not in ids_partidas:
                raise ValueError("Historial de partida incompleto.")
        for fila in datos.get("combates", []):
            if int(fila["id_partida"]) not in ids_partidas:
                raise ValueError("Detalle de combate de partida inexistente.")
        clases = {}
        for fila in datos["clases"]:
            clase = fila["clase"]
            jugados, victorias = int(fila["jug"]), int(fila["vic"])
            if clase not in tipos or clase in clases or not 0 <= victorias <= jugados:
                raise ValueError("Estadisticas por clase invalidas.")
            clases[clase] = {"jug": jugados, "vic": victorias}
        if len(clases) != 3:
            raise ValueError("Faltan clases de heroe.")
        fila = datos["control"][0]
        id_heroe, id_mazmorra = int(fila["id_heroe"]), int(fila["id_mazmorra"])
        heroe = heroes[id_heroe] if id_heroe else None
        mazmorra = mazmorras[id_mazmorra] if id_mazmorra else None
        en_curso = int(fila["en_curso"])
        oro_inicial, usos_iniciales = int(fila["oro_inicial"]), int(fila["usos_iniciales"])
        if en_curso not in (0, 1) or oro_inicial < 0 or usos_iniciales < 0:
            raise ValueError("Control de partida invalido.")
        if en_curso and (heroe is None or mazmorra is None or heroe.vida == 0
                         or mazmorra.completada or usos_iniciales > heroe.items_usados):
            raise ValueError("Partida en curso invalida.")
        self.__gestor = gestor
        self.__heroe = heroe
        self.__mazmorra = mazmorra
        self.__dificultad = fila["dificultad"]
        self.__estadisticas = estadisticas
        self.__eventos = eventos_actuales
        self.__exploraciones = exploraciones
        self.__en_curso = bool(en_curso)
        self.__oro_inicial = oro_inicial
        self.__usos_iniciales = usos_iniciales
        for clase in clases:
            vic_clase[clase]["jug"] = clases[clase]["jug"]
            vic_clase[clase]["vic"] = clases[clase]["vic"]

    def menu(self):
        while True:
            print("\n==============================================")
            print("||          Las criptas de Aurora             ||")
            print("================================================")
            if self.heroe is not None:
                print("Guardado actual: " + os.path.basename(self.carpeta_guardado))
            opcion = pedir_opcion([
                'Jugar', 'Reportes de heroes (Historial)', 'Salir', 'Historial de exploraciones',
                'Guardar partida con nombre', 'Continuar partida', 'Elegir partida guardada',
                'Reportes estadisticos (Pandas)', 'Graficos (Matplotlib)',
                'Ranking de heroes', 'Historial de combates por turno'
            ])

            if opcion == "1":
                if self.__en_curso:
                    print("Primero continua o finaliza la exploracion pendiente.")
                    continue
                self.nuevo_guardado()
                self.crear_personaje()

                print("\nElija su dificultad:")
                dif = pedir_opcion([
                    'Facil (11 salas)', 'Normal (15 salas)', 'Dificil (20 salas)'
                ])
                self.crear_mazmorra(dif)

                self.preparar()

            elif opcion == "2":
                self.gestor.listar_heroes()

            elif opcion == "4":
                self.ver_historial()

            elif opcion == "5":
                self.guardar_como()
            elif opcion == "6":
                self.continuar()
            elif opcion == "7":
                self.elegir_carga()
            elif opcion == "8":
                self.ver_reportes()
            elif opcion == "9":
                self.ver_graficos()
            elif opcion == "10":
                self.gestor.ver_ranking()
            elif opcion == "11":
                self.ver_eventos()
            elif opcion == "3":
                if not self.gestor.heroes and not self.exploraciones and self.mazmorra is None:
                    print("\nSaliendo del juego...")
                    break
                if self.guardar():
                    print("\nSaliendo del juego...")
                    break
            else:
                print("Opcion invalida, intente de nuevo.")

    def continuar(self):
        if self.heroe is None or self.mazmorra is None:
            print("No hay una partida preparada. Elige Jugar.")
            return
        if self.heroe.vida == 0 or self.mazmorra.completada:
            print("La exploracion termino. Puedes iniciar una nueva.")
            return
        if self.__en_curso:
            self.exp_mazmorra()
        else:
            self.preparar()

    def preparar(self):
        while True:
            if self.heroe not in self.gestor.heroes:
                break

            print("\n--- PREPARACION ANTES DE ENTRAR ---")
            sub_opc = pedir_opcion([
                'Ir a la Tienda (comprar items)', 'Ver inventario',
                'Entrar a la mazmorra (Comenzar exploracion)', 'Editar nombre del heroe',
                'Eliminar heroe y volver', 'Volver al menu principal',
                'Guardar y volver al menu principal'
            ])

            if sub_opc == "1":
                self.tienda()
            elif sub_opc == "2":
                self.ver_inventario()
            elif sub_opc == "3":
                print("\n[!] Entrando a las profundidades de la mazmorra!")
                self.exp_mazmorra()
                if self.__en_curso:
                    break
                if self.heroe.vida <= 0 or self.mazmorra.completada:
                    break
                print(f"\nRegresas a salvo a la villa con {self.heroe.oro} monedas de oro.")
                self.crear_mazmorra(self.__dificultad)
            elif sub_opc == "4":
                self.gestor.editar_heroe(self.heroe.nombre)
            elif sub_opc == "5":
                exito = self.gestor.eliminar_heroe(self.heroe.nombre)
                if exito:
                    self.__heroe = None
                    self.__mazmorra = None
                    self.__estadisticas = Est_Partida()
                    self.__eventos = []
                    break
            elif sub_opc == "6":
                break
            elif sub_opc == "7":
                if self.guardar():
                    break
            else:
                print("Opcion invalida.")


    def tablas_reportes(self):
        partidas, eventos, consumos = [], [], []
        for ident, reporte in enumerate(self.exploraciones, 1):
            partidas.append({"partida": ident, "heroe": reporte["heroe"],
                             "clase": reporte["clase"], "nivel": reporte["nivel"],
                             "victoria": int(reporte["resultado"] == "salida"),
                             "oro": reporte["estadisticas"].oro_total})
            eventos.extend(reporte["estadisticas"].historial)
        for ident, heroe in enumerate(self.gestor.heroes, 1):
            filas = heroe.consumos_csv(ident)
            consumos.extend(filas)
            sin_detalle = heroe.items_usados - sum(f["cantidad"] for f in filas)
            if sin_detalle:
                consumos.append({"nombre": "Sin detalle (guardado anterior)", "cantidad": sin_detalle})
        tabla = pd.DataFrame(partidas, columns=["partida", "heroe", "clase", "nivel", "victoria", "oro"])
        salas = pd.DataFrame(eventos, columns=["sala", "tipo", "resultado", "vida_final", "danio", "monstruo"])
        items = pd.DataFrame(consumos, columns=["nombre", "cantidad"])
        victorias = pd.DataFrame({"clase": ["Guerrero", "Picaro", "Mago"], "victorias": [0, 0, 0]})
        monstruos = pd.DataFrame(columns=["monstruo", "danio_promedio"])
        letales = pd.DataFrame(columns=["sala", "tipo", "muertes", "visitas", "mortalidad_pct"])
        usados = pd.DataFrame(columns=["nombre", "cantidad"])
        niveles = pd.DataFrame(columns=["clase", "nivel_promedio"])
        if not tabla.empty:
            victorias = tabla.groupby("clase")["victoria"].sum().reindex(
                ["Guerrero", "Picaro", "Mago"], fill_value=0).reset_index(name="victorias")
            niveles = tabla.groupby("clase")["nivel"].mean().reset_index(name="nivel_promedio")
        if not salas.empty:
            combates = salas[salas["monstruo"] != ""]
            monstruos = combates.groupby("monstruo")["danio"].mean().reset_index(name="danio_promedio")
            monstruos = monstruos.sort_values("danio_promedio", ascending=False)
            salas["muertes"] = (salas["vida_final"] == 0).astype(int)
            letales = salas.groupby(["sala", "tipo"])["muertes"].agg(["sum", "count"]).reset_index()
            letales = letales.rename(columns={"sum": "muertes", "count": "visitas"})
            letales["mortalidad_pct"] = 100 * letales["muertes"] / letales["visitas"]
            letales = letales.sort_values(["muertes", "mortalidad_pct"], ascending=False)
        if not items.empty:
            usados = items.groupby("nombre")["cantidad"].sum().reset_index()
            usados = usados.sort_values("cantidad", ascending=False)
        return {"Victorias de mazmorra por clase": victorias,
                "Danio recibido promedio por encuentro con monstruo": monstruos,
                "Salas mas letales (numero y tipo)": letales,
                "Consumibles mas usados (todo el guardado)": usados,
                "Oro neto ganado por exploracion": tabla[["partida", "heroe", "oro"]],
                "Nivel promedio al finalizar por clase": niveles}

    def ver_reportes(self):
        print("\n--- REPORTES DEL GUARDADO ACTUAL ---")
        print("Exploraciones finalizadas; la exploracion en curso se excluye.")
        print("Los consumibles incluyen todos los usos registrados, tambien fuera de exploracion.")
        for titulo, tabla in self.tablas_reportes().items():
            print("\n" + titulo)
            print("Sin datos todavia." if tabla.empty else tabla.to_string(index=False, float_format="%.2f"))

    def ver_graficos(self):
        while True:
            print("\n--- GRAFICOS DEL GUARDADO ACTUAL ---")
            opcion = pedir_opcion([
                'Victorias de mazmorra por clase', 'Tipos de sala visitados',
                'Vida por sala de una exploracion', 'Top 5 monstruos por danio recibido',
                'Distribucion del oro neto ganado', 'Volver'
            ])
            if opcion == "6":
                return
            self.graficar(opcion)

    def graficar(self, opcion, numero=None):
        if opcion not in ("1", "2", "3", "4", "5"):
            print("Opcion invalida.")
            return None
        if not self.exploraciones:
            print("No hay exploraciones finalizadas. Juega o carga un guardado con historial.")
            return None
        reportes = self.tablas_reportes()
        if opcion == "3":
            if numero is None:
                print("Elige una exploracion para ver su vida al terminar cada sala:")
                opciones = [f"{r['heroe']} ({r['clase']}) - {r['resultado']}"
                            for r in self.exploraciones] + ['Cancelar']
                respuesta = pedir_opcion(opciones)
                if respuesta == str(len(opciones)):
                    return None
                if not respuesta.isdigit():
                    print("Opcion invalida.")
                    return None
                numero = int(respuesta)
            if not 1 <= numero <= len(self.exploraciones):
                print("Opcion invalida.")
                return None
            eventos = self.exploraciones[numero - 1]["estadisticas"].historial
        else:
            eventos = [evento for r in self.exploraciones for evento in r["estadisticas"].historial]
        salas = pd.DataFrame(eventos, columns=["sala", "tipo", "vida_final"])
        monstruos = reportes["Danio recibido promedio por encuentro con monstruo"].head(5)
        if (opcion in ("2", "3") and salas.empty) or (opcion == "4" and monstruos.empty):
            print("No hay datos para este grafico todavia.")
            return None
        figura, eje = plt.subplots(figsize=(8, 5))
        try:
            if opcion == "1":
                tabla = reportes["Victorias de mazmorra por clase"]
                eje.bar(tabla["clase"], tabla["victorias"], color="steelblue")
                eje.set(title="Victorias de mazmorra por clase", xlabel="Clase", ylabel="Victorias")
                maximo = int(tabla["victorias"].max())
                eje.set_yticks(range(0, maximo + 1, max(1, maximo // 10)))
                nombre = "victorias_clase"
            elif opcion == "2":
                tipos = salas["tipo"].value_counts()
                eje.pie(tipos, labels=tipos.index, autopct="%1.1f%%")
                eje.set_title("Tipos de sala visitados")
                nombre = "tipos_sala"
            elif opcion == "3":
                eje.plot(salas["sala"], salas["vida_final"], marker="o", color="seagreen")
                eje.set(title=f"Vida por sala - Exploracion {numero}",
                        xlabel="Sala visitada", ylabel="Vida al terminar la sala (HP)")
                eje.set_xticks(salas["sala"])
                eje.set_ylim(bottom=0)
                nombre = "vida_exploracion_" + str(numero)
            elif opcion == "4":
                eje.bar(monstruos["monstruo"], monstruos["danio_promedio"], color="indianred")
                eje.set(title="Top 5 monstruos por danio recibido promedio",
                        xlabel="Monstruo", ylabel="Danio recibido (HP por encuentro)")
                nombre = "monstruos_dificiles"
            else:
                oro = reportes["Oro neto ganado por exploracion"]["oro"]
                eje.hist(oro, bins=min(10, len(oro)), edgecolor="black", color="goldenrod")
                eje.set(title="Distribucion del oro neto ganado",
                        xlabel="Monedas netas ganadas por exploracion", ylabel="Exploraciones")
                eje.set_yticks(range(0, len(oro) + 1, max(1, len(oro) // 10)))
                nombre = "oro_exploraciones"
            figura.tight_layout()
            carpeta = self.carpeta_guardado + "/graficos"
            os.makedirs(carpeta, exist_ok=True)
            ruta = carpeta + "/" + nombre + ".png"
            figura.savefig(ruta, dpi=150)
            print("Grafico guardado en " + ruta)
            plt.show()
            return ruta
        except OSError:
            print("No se pudo guardar el grafico. Revisa la carpeta y sus permisos.")
            return None
        finally:
            plt.close(figura)

    def ver_eventos(self):
        print("\n--- HISTORIAL DE COMBATES POR TURNO ---")
        reportes = list(self.exploraciones)
        if self.__en_curso:
            reportes.append(self.reporte_actual("en curso"))
        if not reportes:
            print("No hay exploraciones con historial de combate.")
        for numero, reporte in enumerate(reportes, 1):
            print(f"\nExploracion {numero}: {reporte['heroe']} | {reporte['resultado']}")
            acciones = reporte.get("eventos", [])
            if not acciones:
                print("Sin detalle por turno: no hubo combates o el guardado es anterior.")
            detalladas = [evento.sala for evento in acciones]
            faltantes = [e["sala"] for e in reporte["estadisticas"].historial
                         if e["tipo"] == "monstruo" and e["sala"] not in detalladas]
            if acciones and faltantes:
                print("Salas con resumen, sin turnos anteriores: " + str(faltantes))
            for evento in acciones:
                evento.mostrar()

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
        rol = pedir_opcion(['Guerrero', 'Picaro', 'Mago'])

        if rol == "1":
            self.__heroe = Guerrero(nombre)
        elif rol == "2":
            self.__heroe = Picaro(nombre)
        elif rol == "3":
            self.__heroe = Mago(nombre)
        else:
            print("Opcion invalida, se asigna Guerrero por defecto.")
            self.__heroe = Guerrero(nombre)

        self.__en_curso = False
        self.__estadisticas = Est_Partida()
        self.__eventos = []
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
        self.__en_curso = False
        self.__estadisticas = Est_Partida()
        self.__eventos = []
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

        if not self.__en_curso:
            self.__estadisticas = Est_Partida()
            self.__eventos = []
            self.__oro_inicial = self.heroe.oro
            self.__usos_iniciales = self.heroe.items_usados
            self.__en_curso = True
        oro_inicial = self.__oro_inicial
        usos_iniciales = self.__usos_iniciales
        res = "retirado"

        while not self.mazmorra.completada and self.heroe.vida > 0:
            print(f"\n--- ESTADO: {self.heroe.nombre} ({self.heroe.vida}/{self.heroe.vida_max} HP) | Oro: {self.heroe.oro} ---")
            opc = pedir_opcion([
                'Avanzar a la siguiente sala', 'Ver estado del heroe', 'Ver inventario',
                'Usar consumible', 'Retirarse de la mazmorra', 'Guardar y volver al menu principal'
            ])

            if opc == "1":
                vida_antes = self.heroe.vida
                oro_antes = self.heroe.oro

                res, nom_m, dano_m = self.mazmorra.expl_sala(self.heroe, self.__eventos)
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
            elif opc == "6":
                if self.guardar():
                    return
            else:
                print("Opcion invalida.")

        self.__en_curso = False
        self.estadisticas.oro_total = max(0, self.heroe.oro - oro_inicial)
        self.estadisticas.items_uso = self.heroe.items_usados - usos_iniciales
        self.estadisticas.calc_report(self.heroe)

        if self.heroe.vida == 0:
            res = "derrota"
        self.__exploraciones.append(self.reporte_actual(res))
        self.heroe.registrar_fin(self.estadisticas.salas_exp, self.estadisticas.oro_total, res)


if __name__ == "__main__":
    juego = Partida()
    juego.migrar_antiguo()
    juego.menu()
