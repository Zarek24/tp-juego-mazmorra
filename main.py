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

class Mazmorra:
    def __init__(self, salas):
        self.salas = salas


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
                        print("    (El sistema de combate y salas se activará con los módulos 3 y 4).")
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
if __name__ == "__main__":
    juego = Partida()
    juego.menu()
