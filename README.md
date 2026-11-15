# Las Criptas de Aurora

Juego RPG de consola. Ejecutar con `python main.py`.

## Encapsulamiento

Todos los atributos de instancia se almacenan con doble guion bajo
(por ejemplo, `__vida`). El acceso se ofrece mediante propiedades públicas.
Python cambia internamente el nombre de estos atributos; no es una barrera
absoluta de seguridad, sino una forma de evitar accesos accidentales.

`heroe.vida = 999` llama al setter de `vida`, que limita el valor al máximo.
`heroe.vida -= 200` también pasa por ese setter y nunca deja vida negativa.
El maná se mantiene entre cero y su máximo; reducir cualquiera de los máximos
también ajusta el valor actual. El nivel y la experiencia necesaria tienen un
mínimo de uno. Oro, experiencia, ataque, defensa y contadores no son negativos.
Los nombres de héroes no pueden estar vacíos y el crítico está entre 0 y 100.

Las propiedades sin setter permiten consultar el rol, las colecciones, los
datos de los ítems y las referencias del controlador sin reemplazarlos desde
fuera. Las listas siguen siendo mutables: por ejemplo, el inventario permite
`append` y `remove`. El almacenamiento privado no impide modificar los objetos
que una propiedad devuelve.

En UML, representar el almacenamiento como `- __vida: int` y la propiedad
pública de acceso como `+ vida: int {property}`. Los métodos de comportamiento
siguen siendo públicos. Los atributos heredados se muestran en la clase base.

## Verificación

Ejecutar `python -m unittest discover -s tests -v`.

## Simplificación del código

- `usar_pocion(heroe)` comparte la selección y consumo dentro y fuera del combate.
- La tienda elige primero el producto y luego realiza una sola lógica de compra.
- El combate comparte ataque, poción y huida, y delega las habilidades al héroe.
- Los límites de vida y maná se controlan en sus setters, sin repetirlos en
  cada efecto. Los datos usados solo por su propia clase, como las rutas y
  los máximos del reporte, no necesitan propiedades públicas.

Esta rama sigue siendo un avance: aún faltan los ítems abstractos,
la persistencia y los gráficos del trabajo final.

## Como leer el programa

Empieza por las ultimas lineas: `juego = Partida()` construye el controlador y
`juego.menu()` inicia la interaccion. Luego lee `Partida.menu()`,
`crear_personaje()`, `crear_mazmorra()` y `exp_mazmorra()`.

En `Partida.__init__`, `self.__heroe = None` significa que todavia no se eligio
un personaje. `Guerrero(nombre)` crea el objeto; al asignarlo a `self.__heroe`,
Partida guarda una referencia a ese objeto. El constructor de Guerrero llama
al constructor de Heroe mediante `super().__init__` para inicializar los datos
comunes. La creacion del objeto y el almacenamiento de su referencia son dos
pasos distintos. Partida elige cuando crearlo; Heroe inicializa sus datos.

Cada clase esta ordenada como: descripcion, constructor, propiedades y acciones.
Las secciones del archivo agrupan heroes, inventario, registro, exploracion,
combate, estadisticas y controlador. En VS Code, el panel Esquema (Outline)
permite saltar directamente a una clase o metodo.


## Héroes abstractos y habilidades

`Heroe(ABC)` define `habilidad_especial(enemigo)` con `@abstractmethod`.
No se puede crear un Heroe directamente ni una subclase que no implemente
esa habilidad. Guerrero, Picaro y Mago sí son clases concretas.

- Guerrero: golpe fuerte, fuerza de ataque multiplicada por 1,5 y redondeada
  hacia abajo; se resta la defensa del enemigo y se aplica un mínimo de 5.
- Picaro: golpe preciso, ataque que descuenta solo la mitad de la defensa
  enemiga (división entera), con un mínimo de 5. Su ataque normal conserva
  la probabilidad de crítico.
- Mago: hechizo, cuesta 40 de maná, duplica el ataque, descuenta la mitad de
  la defensa y aplica un mínimo de 10. Sin maná suficiente pierde el turno.
  Conserva la curación de 30 de vida por 100 de maná.

En combate: 1 atacar, 2 habilidad especial, 3 poción y 4 huir.
Mago añade 5 para curarse. Guerrero y Picaro no consumen recursos al usar
su habilidad; este es un punto ajustable del balance del juego.

El controlador obtiene las opciones con `opciones_especiales()` y ejecuta
el método del objeto elegido. No necesita comprobar el rol para las habilidades.
Los ataques, el estado particular y la recuperación de maná también se
resuelven mediante métodos redefinidos. Los condicionales de tienda y de
creación de personajes siguen existiendo porque resuelven otras decisiones.
