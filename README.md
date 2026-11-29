# Las Criptas de Aurora

Juego RPG de consola. Esta versión requiere Pandas.

Desde la carpeta del proyecto:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

En Windows, la activación del entorno es `.venv\Scripts\activate`.
Ejecutar desde la misma carpeta del proyecto para encontrar `saves/`.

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

- `usar_consumible(heroe)` comparte la selección y consumo dentro y fuera del combate.
- La tienda elige primero el producto y luego realiza una sola lógica de compra.
- El combate comparte ataque, poción y huida, y delega las habilidades al héroe.
- Los límites de vida y maná se controlan en sus setters, sin repetirlos en
  cada efecto. Los datos usados solo por su propia clase, como las rutas y
  los máximos del reporte, no necesitan propiedades públicas.

Esta rama sigue siendo un avance. El guardado y la carga con Pandas ya están
implementados; los gráficos y otros pendientes del final todavía no.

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

Cada clase agrupa constructor, propiedades y acciones. En VS Code, el panel
Esquema (Outline) permite saltar directamente a una clase o metodo.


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

En combate: 1 atacar, 2 habilidad especial, 3 consumible y 4 huir.
Mago añade 5 para curarse. Guerrero y Picaro no consumen recursos al usar
su habilidad; este es un punto ajustable del balance del juego.

El controlador obtiene las opciones con `opciones_especiales()` y ejecuta
el método del objeto elegido. No necesita comprobar el rol para las habilidades.
Los ataques, el estado particular y la recuperación de maná también se
resuelven mediante métodos redefinidos. Los condicionales de tienda y de
creación de personajes siguen existiendo porque resuelven otras decisiones.


## Ítems abstractos y efectos

`Item(ABC)` exige implementar `aplicar_efecto(heroe)`. Sus subclases son:

- `PocionVida`: recupera hasta 50 de vida.
- `PocionMana`: recupera hasta 40 de maná. Si el héroe no utiliza maná,
  falla sin retirar la poción del inventario ni consumir el turno.
- `ElixirFuerza`: aumenta el ataque en 5 permanentemente, se consume una vez.
- `Arma`: aumenta el ataque en 5 al comprar y equipar.
- `Armadura`: aumenta la defensa en 5 al comprar y equipar.

La tienda muestra 1 vida, 2 arma y 3 armadura. Guerrero y Picaro tienen
4 elixir y 5 salir; Mago tiene 4 maná, 5 elixir y 6 salir. La poción de
maná cuesta 10 de oro y el elixir 20. Los consumibles se aplican desde el inventario
o durante el combate. El equipo no aparece en la selección de consumibles,
para evitar aplicar varias veces su efecto. Vida y maná respetan sus máximos;
un consumible válido se gasta incluso si su recurso ya estaba al máximo.

El inventario llama a `item.aplicar_efecto(heroe)` y solo retira el objeto si
el método devuelve `True`. Los efectos no se seleccionan con condicionales
por tipo: cada subclase implementa el suyo. Se conserva el equipamiento
acumulable del juego original.


## Avance para el Hito 1

La [base técnica del informe](docs/hito1.md) describe el alcance implementado,
el diseño de CSV, reportes y gráficos, y los pendientes. El [UML actual](docs/clases.mmd)
se puede abrir en un visor Mermaid. Esa documentación corresponde al primer hito. Ahora se requiere Pandas;
los gráficos siguen pendientes para la versión final.

La opción 4 del menú principal muestra el historial de exploraciones de la
sesión. Ahora el historial se guarda en CSV al salir por el menú. El reporte cuenta consumibles
usados en combate y exploración y distingue tesoros de recompensas de combate.
Regenerar una mazmorra crea salas nuevas y reinicia posición, rutas y estado.


## Diagramas UML

[UML del Hito 1: imágenes, PDF y explicación](docs/UML.md).
Azul identifica lo implementado y ámbar el diseño previsto para el final.



## Avance de monstruos orientados a objetos

`Monstruo` es abstracta; `Gato`, `Payaso`, `Zombies` y `Leviatan` implementan
habilidades especiales. Todos sus atributos se almacenan de forma privada;
la vida se modifica mediante una propiedad validada.

La generación conserva las probabilidades 35 %, 35 %, 25 % y 5 % mediante
`random.randint`. Cada turno enemigo tiene un 15 % de probabilidad de habilidad
especial. Se conservan las estadísticas y multiplicadores del archivo recibido;
el balance todavía requiere revisión. Los reportes acumulan vida efectivamente
perdida tanto en ataques normales como especiales.

Las pruebas se adaptaron al uso de objetos en lugar de diccionarios. El UML
actualizado está en docs/UML.md; los archivos del primer hito se conservan como
antecedentes y se distinguen de las láminas actuales.

La clase Evento con historial por turno, las salas con efectos polimórficos,
los consumos por nombre, las métricas agregadas, el ranking y los gráficos
ya están implementados. La documentación de entrega debe sincronizarse con
esta versión y con las decisiones pendientes del equipo.


## Guardado y carga con Pandas

- Al iniciar, elegir **7** para seleccionar un guardado de `saves/`.
  La migración de los antiguos CSV de la raíz se realiza automáticamente una vez.
- Menú principal: **5 Guardar con nombre**, **6 Continuar**, **7 Elegir guardado**.
- Preparación: **7 Guardar y volver**.
- Exploración: **6 Guardar y volver** conserva una incursión sin finalizarla.
- Salir por la opción 3 guarda antes de cerrar. Cerrar la terminal a la fuerza
  no garantiza conservar lo que se hizo desde el último guardado.
- Cada carpeta de `saves/` es un guardado independiente. Al elegir Jugar se
  propone el siguiente nombre libre: partida1, partida2, etc. Solo hay una
  incursión activa dentro de cada guardado.

Se guardan los héroes, atributos de cada subclase, inventarios, mejoras ya
aplicadas, mazmorras de exploraciones anteriores y la actual, salas visitadas,
rutas restantes, reportes y porcentajes de combate por clase. El guardado se
hace entre salas: no pausa un turno de combate ni conserva un enemigo a mitad
de batalla. Continuar no regenera la mazmorra ni duplica experiencia o equipo.

Los archivos generados son `heroes.csv`, `items.csv`, `mazmorras.csv`,
`salas.csv`, `rutas.csv`, `partidas.csv`, `eventos.csv`, `clases.csv` y
`control.csv`, además de `consumos.csv` para los usos por nombre de consumible
y `combates.csv` para los objetos Evento de cada acción de combate.
Se almacenan dentro de la carpeta del guardado seleccionado;
copiar esa carpeta completa para trasladar el progreso. No cambiar sus
cabeceras o relaciones a mano. `partidas.csv` reserva el ID 0 para la fotografía
del reporte actual; los IDs mayores que 0 son exploraciones finalizadas.
Esa fila 0 no debe sumarse otra vez como una partida terminada al calcular
estos reportes. Los resúmenes por sala de `eventos.csv` conservan su formato de diccionario.
Los detalles por turno sí son instancias de `Evento` y se guardan en `combates.csv`.

Si una carga detecta archivos incompletos, referencias inexistentes o ciertos
datos inválidos, no sustituye la partida en memoria. Los CSV se escriben uno
por uno: no son una base de datos transaccional. Mantener una copia de los
once archivos antes de modificarlos manualmente.

### Relación con los PDF del curso

- Semana 12, p. 31–32: DataFrame desde listas y diccionarios.
- Semana 12, p. 35–37: `read_csv`, `to_csv`, `index=False`.
- Semana 13, p. 9: acceso mediante `.loc`.
- Semana 13: gráficos con `plot`, `bar`, `hist` y `pie`, usados en la opción 9.
  Matplotlib se agrega como dependencia; no se requiere importar NumPy directamente.
- Casos complejos: integración de clases, atributos privados, propiedades y
  bibliotecas de datos. Es un conjunto de casos, no un PDF identificado como
  semana 14.

Los parámetros `dtype=str` y `keep_default_na=False` evitan convertir nombres
como "NA" y campos vacíos en valores desconocidos al cargar. El manejo de
archivos ausentes, errores de lectura/escritura y validaciones es código de
integración del proyecto: los PDF no muestran todos esos controles ni permiten
asegurar por sí solos qué otros temas se vieron en clase. No se utiliza JSON,
SQLite, reflexión con `hasattr` ni manejo de `KeyboardInterrupt`.

Pruebas: `python -m unittest discover -s tests -v`.


## Carpetas de guardado

```text
saves/
  partida1/
    heroes.csv
    items.csv
    mazmorras.csv
    salas.csv
    rutas.csv
    partidas.csv
    eventos.csv
    clases.csv
    control.csv
  partida2/
    ...sus propios CSV...
```

La opción 5 permite indicar un nombre (letras, números, guion y guion bajo).
Enter conserva el nombre propuesto. Si se elige otra carpeta ya existente,
el juego pide confirmar antes de sobrescribirla. La opción 7 muestra los
guardados disponibles; cargar uno sustituye el estado de la sesión, no mezcla
los héroes de dos carpetas. Si hay una incursión en curso, se pide confirmar.

Salir por el menú y guardar desde la exploración utilizan la carpeta actual.
Salir sin iniciar o cargar una partida no crea un guardado vacío ni pisa uno
existente. Cada carpeta contiene una fotografía completa del registro de
héroes, historial y partida activa de esa sesión; no equivale necesariamente
a un único héroe o una única incursión.

Si se encuentran los antiguos CSV junto a main.py y no existe un control.csv
en saves/partida1, al iniciar se leen y validan. Primero se escribe una copia
en saves/partida1 y luego se trasladan los originales a
saves/_respaldo_anterior. El respaldo conserva los bytes originales y no
aparece entre las partidas cargables. Si falla el traslado, la copia migrada
sigue disponible y el juego informa que quedaron archivos originales por mover.
Nunca se sustituye una partida1 que ya tenga su control.csv.

Para crear, listar y mover carpetas se añadió `os`, de la biblioteca estándar:
`os.makedirs`, `os.listdir`, `os.rename` y consultas de rutas con `os.path`.
Estas operaciones de carpetas no están ejemplificadas en los PDF recibidos.
No requieren instalar otra dependencia, pero debe verificarse su uso frente
al criterio del docente sobre contenidos del curso.

## Organización del código

`pedir_opcion` muestra y numera los menús. Las subclases de `Monstruo`
conservan sus habilidades y comparten el cálculo de estadísticas y daño.
`Heroe.registrar_fin` actualiza sus contadores privados al terminar una
exploración. `Partida.reporte_actual` reúne los datos que usan el guardado
y el historial. La lectura y validación de los CSV sigue siendo explícita.

## Reportes con Pandas

La opción **8. Reportes estadísticos** del menú principal muestra seis tablas
calculadas con DataFrame, `groupby`, `sum`, `mean` y `sort_values`:

- Victorias de mazmorra por clase: solo cuenta llegar a la salida, no combates ganados.
- Daño recibido promedio por encuentro con cada monstruo: incluye huidas,
  derrotas y encuentros con cero daño; no es el daño por golpe ni el daño infligido.
- Salas más letales: agrupa por número de sala y tipo, con muertes, visitas y
  porcentaje de mortalidad. Incluye trampas y ordena primero por muertes.
- Consumibles más usados: cuenta usos exitosos por nombre en todo el guardado,
  incluso fuera de exploración y durante la incursión activa. No cuenta compras,
  equipo ni intentos fallidos. Los usos anteriores sin detalle se muestran aparte.
- Oro neto ganado por exploración: conserva la diferencia entre oro final e
  inicial, limitada a cero, que ya registraba el juego; las compras reducen ese valor.
- Nivel promedio al terminar por clase: cada exploración finalizada aporta su nivel.

Salvo el reporte de consumibles, las métricas usan solo exploraciones finalizadas
(victoria, derrota o retirada). La partida en curso se excluye para evitar duplicar
el reporte actual. Los resultados pertenecen a la sesión/guardado cargado: no se
mezclan carpetas `partida1`, `partida2`, etc., que podrían ser copias del mismo historial.
Consultar no guarda ni modifica los datos. Se pueden consultar después de cargar.

`consumos.csv` contiene `id_heroe,nombre,cantidad` y queda en la misma carpeta
que los demás CSV. Si falta en un guardado anterior, se puede cargar: los usos
antiguos figuran como «Sin detalle (guardado anterior)». Los consumos nuevos sí
conservan su nombre. Una fila corrupta o un héroe inexistente invalida la carga.
El ranking está disponible en la opción 10 del menú principal.

## Gráficos con Matplotlib

Actualizar las dependencias con `python -m pip install -r requirements.txt`.
La opción **9. Gráficos** del menú principal permite elegir:

1. Barras: victorias de mazmorra por clase.
2. Pastel: distribución de tipos de sala visitados.
3. Líneas: vida al terminar cada sala de la exploración que elijas.
4. Barras: hasta cinco monstruos con mayor daño recibido promedio por encuentro.
5. Histograma: oro neto ganado por exploración.
6. Volver al menú principal.

Se usan solo exploraciones finalizadas del guardado actual, con las mismas
reglas de los reportes. El pastel cuenta visitas registradas; no incluye salas
sin visitar. La línea empieza tras la primera sala registrada: no inventa una
vida inicial. Permite comparar las salas dentro de una exploración y conserva
los valores cero de una muerte. Solo hay cuatro tipos de monstruo actualmente,
por lo que el top puede contener menos de cinco barras.

Cada gráfico se guarda automáticamente como PNG en
`saves/<nombre_del_guardado>/graficos/` y se abre con Matplotlib. Cierra la
ventana para volver al menú de gráficos. En entornos sin interfaz gráfica,
el PNG sigue disponible en esa carpeta. Repetir un gráfico actualiza su imagen;
las líneas usan nombres como `vida_exploracion_1.png` para conservar la selección.
No modifica los CSV ni requiere volver a guardar la partida. Si no hay datos
suficientes, muestra un mensaje. Las imágenes se pueden incorporar al informe.

## UML actualizado

El [diagrama de clases actual](docs/UML.md) representa las 28 clases implementadas,
con los atributos privados, las propiedades públicas y los métodos, incluidos
el guardado, los reportes y los gráficos. Incluye seis láminas para el informe
y la presentación: vista general, héroes, ítems, monstruos, mazmorra y control.

- [PDF completo](docs/uml-actual/UML-actual.pdf).
- [ZIP con PNG, SVG y fuentes editables](docs/uml-actual/UML_Aurora_actual.zip).
- [Mermaid completo](docs/clases.mmd).

Las imágenes antiguas de `docs/uml/` corresponden al Hito 1; usar las nuevas
imágenes de `docs/uml-actual/` para describir el programa actual.

## Ranking de héroes

La opción **10. Ranking de héroes** delega en `GestionHeroes`, que genera y
muestra una tabla ordenada con Pandas:
primero victorias de mazmorra, después nivel actual y finalmente oro acumulado
por exploraciones finalizadas (`total_oro`), de mayor a menor. Una victoria
significa llegar a la salida; ganar un combate no suma una victoria de mazmorra.
Los empates mantienen el orden de registro. Se muestra el ID del héroe para
poder distinguir nombres repetidos: no se agrupan personajes por su nombre.

El ranking pertenece al guardado cargado y sus héroes registrados; no suma otras
carpetas que podrían ser copias del mismo historial. El oro es la suma de las
ganancias netas de exploraciones finalizadas, limitadas a cero, que ya registra
el juego. El nivel refleja el estado actual del personaje. Consultar el ranking
no cambia el orden del registro ni genera archivos adicionales.

El contador privado `Heroe.__victorias` se consulta mediante una propiedad de
solo lectura y se almacena en la nueva columna `victorias` de `heroes.csv`.
Se conserva al renombrar, guardar y cargar. Los CSV anteriores sin esa columna
se aceptan: el contador se reconstruye únicamente cuando el nombre/clase identifica
un héroe único y su historial coincide con la cantidad de exploraciones jugadas.
Si hay ambigüedad (por ejemplo, nombres duplicados o cambiados), se informa al
cargar y el contador empieza en cero para registrar las nuevas victorias, sin
atribuir resultados históricos al personaje equivocado.

## Salas abstractas y efectos polimórficos

`Sala(ABC)` define `aplicar_efecto(heroe)`. Las clases `SalaDescanso`,
`SalaTrampa`, `SalaTesoro`, `SalaMonstruo` y `SalaSalida` implementan sus propios
efectos. Mazmorra llama a ese método sin seleccionar el efecto mediante if/elif.
Las fórmulas, probabilidades y opciones del jugador se mantienen.

`SalaPendiente` representa las habitaciones cuyo evento todavía no se descubre.
Al elegir un camino, `Mazmorra.crear_sala` construye la subclase correspondiente y Mazmorra
la coloca en su colección, conservando número y dificultad. La sala descubierta
se marca visitada. La salida existe como `SalaSalida` desde la generación inicial;
su resultado indica a Mazmorra que la exploración terminó.

Todos los atributos de sala siguen siendo privados. `tipo` es una propiedad de
solo lectura para evitar que el nombre del tipo contradiga el comportamiento
del objeto. La fábrica valida el tipo y las dificultades: 0 para salida y 1–3
para el resto. Una `SalaPendiente` no ejecuta un efecto accidentalmente.

La estructura de `salas.csv` se conserva: `id_mazmorra,num,tipo,dif,visitada`.
Al cargar, el valor de tipo reconstruye la subclase correcta, incluidas las
pendientes y la salida; no se ejecutan efectos durante la reconstrucción.
Un guardado no puede declarar una sala visitada que todavía esté pendiente.
La composición se mantiene: Mazmorra crea, contiene, descubre y reinicia salas.

## Integración del aporte de Servet

Se integraron la ubicación del ranking en `GestionHeroes`, la fábrica de salas
como método de `Mazmorra` y el registro del daño efectivo de las trampas. Si una
trampa calcula 30 puntos pero el héroe solo tiene 3 HP, registra y muestra 3 HP
perdidos. Esto corrige los máximos e historiales de las nuevas exploraciones;
los registros anteriores no se recalculan.

El [detalle del aporte](docs/APORTE_SERVET.md) identifica lo recibido, las
adaptaciones y las verificaciones. El archivo original se conserva en la rama
[`aportes/servet-ranking-salas`](https://github.com/Zarek24/tp-juego-mazmorra/tree/aportes/servet-ranking-salas).

## Evento e historial de combate por turno

La opción **11. Historial de combates por turno** permite consultar las acciones
registradas en las exploraciones finalizadas y en la incursión activa pausada.
Cada `Evento` almacena atributos privados: sala, turno, actor, acción, daño,
curación, vida restante del héroe y del monstruo, maná, resultado y detalle.
Sus datos se consultan como una copia mediante `a_fila()`; no hay setters.
`Partida.__eventos` contiene los objetos de la incursión actual y cada reporte
finalizado conserva su colección anterior.

Se registra el inicio del combate, cada acción del héroe y del monstruo, y las
recompensas. También quedan los consumibles cancelados, las habilidades sin
maná, las opciones inválidas y los intentos de huida fallidos o exitosos. El turno
avanza después de la respuesta enemiga; cancelar un consumible no consume turno.
El contador empieza en 1 para cada encuentro. El daño y la curación representan
cambios reales de HP, acotados por la vida disponible. El detalle identifica el
consumible usado y las recompensas; la recuperación por subir de nivel se registra
en el evento de recompensa. Los efectos sobre ataque o defensa se identifican
por el nombre del objeto, sin añadir otra fuente de cálculo para los reportes.

`combates.csv` añade el detalle a los otros diez CSV de cada guardado:

```text
id_partida,orden,sala,turno,actor,accion,vida_heroe,vida_monstruo,danio,curacion,mana,resultado,detalle
```

`id_partida` relaciona las filas con el reporte y `orden` conserva su secuencia.
La fila de reporte 0 es el estado actual, igual que en los demás archivos;
los IDs mayores representan las exploraciones finalizadas. El historial mostrado
no repite el estado actual cuando ya corresponde a una exploración archivada.

Los resúmenes por sala siguen alimentando los reportes y gráficos. Los eventos
por turno son un detalle adicional: no se suman otra vez a las métricas existentes.
Al cargar se validan valores, actor/acción, resultados, orden y referencias a salas
de monstruos visitadas con resumen. Una carga inválida no reemplaza la partida.

Se pueden abrir los guardados anteriores que no contienen `combates.csv`.
Conservan sus resúmenes y las acciones nuevas empiezan a registrarse desde que
se continúa jugando. Los turnos pasados no se inventan; el visor indica si hay
salas con resumen pero sin detalle anterior. No se admite guardar un combate a
mitad de turno: el guardado continúa siendo entre salas.
