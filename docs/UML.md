# UML actual — Las Criptas de Aurora

Modelo de las 28 clases implementadas en `main.py` de la rama
`avances/trabajo-final`, actualizado con salas polimórficas, ranking y eventos de combate. Incluye la persistencia,
los consumos por ítem, los reportes con Pandas y los gráficos con Matplotlib.
Los diagramas no cambian el programa.

[Descargar las seis láminas en PDF](uml-actual/UML-actual.pdf).
[Fuente Mermaid completa](clases.mmd).

## Cómo leerlo

- `-`: atributo privado, con el nombre exacto `__atributo` del código.
- `+`: operación o propiedad pública.
- `property R`: propiedad consultable sin setter. `R/W`: tiene getter y setter.
- `«abstracta»`: no se instancia directamente. La operación marcada abstracta
  debe implementarse en las subclases.
- Triángulo vacío: herencia, apunta a la clase base.
- Rombo lleno: composición, colocado en el contenedor. Rombo vacío: agregación.
- Flecha continua: referencia o asociación. Discontinua: dependencia temporal.
- `0..1`: ninguno o uno; `1`: uno; `0..*`: ninguno o varios; `10..*`: diez o más.

**`- __vida` y `+ vida` no son dos vidas diferentes.** El primero almacena el dato;
el segundo es la propiedad pública que controla el acceso. Se separan en las
imágenes para mostrar cómo funciona el encapsulamiento. En Mermaid se enumeran
como miembros con distinta visibilidad; las propiedades públicas no representan
almacenamiento adicional.

Los constructores `__init__` son operaciones públicas especiales, aunque su
nombre tenga doble guion bajo. Los diagramas incluyen sus parámetros, omitiendo
los valores predeterminados y `self`. No se inventan anotaciones de tipo que el
código no declara. Los atributos heredados se muestran en la clase base.
Los compartimentos vacíos se omiten; las subclases heredan los miembros de la clase base.

## 1. Vista general

![Relaciones generales](uml-actual/00-general.svg)

## 2. Héroes

![Héroes](uml-actual/01-heroes.svg)

`Heroe` es abstracta. `Guerrero`, `Picaro` y `Mago` implementan
`habilidad_especial`. Mago añade maná; Pícaro, probabilidad de crítico.

## 3. Ítems

![Ítems](uml-actual/02-items.svg)

Las cinco subclases implementan `aplicar_efecto`. El inventario conserva sus
referencias. El equipo aplica mejoras al comprar; los consumibles registran
sus usos exitosos por nombre en el héroe.

## 4. Monstruos

![Monstruos](uml-actual/03-monstruos.svg)

`Monstruo` ya está implementada como clase abstracta. Las cuatro subclases
implementan sus habilidades y comparten el cálculo de estadísticas y daño.
El nombre exacto de la clase del programa es `Zombies`.

## 5. Mazmorra y salas

![Mazmorra y salas](uml-actual/04-mazmorra.svg)

La mazmorra crea y reemplaza sus salas: composición. `Sala` es abstracta y exige
`aplicar_efecto(heroe)`. `SalaDescanso`, `SalaTrampa`, `SalaTesoro`, `SalaMonstruo`
y `SalaSalida` implementan su propio efecto. `SalaPendiente` representa una sala
sin descubrir: al elegir el camino, la fábrica `Mazmorra.crear_sala` crea la subclase y
Mazmorra la incorpora a su colección. Una pendiente no aplica un efecto.
El constructor permite un mínimo de diez salas; el menú ofrece 11, 15 y 20.
El tipo es de solo lectura y los CSV reconstruyen las mismas subclases sin
volver a ejecutar los efectos.

## 6. Control, estadísticas y persistencia

![Control y persistencia](uml-actual/05-control.svg)

`Partida` coordina el juego y crea su gestor y servicio de archivos. Comienza sin
héroe ni mazmorra (`None`). Al crearlos, conserva sus referencias. Además mantiene
las exploraciones finalizadas, cada una con su mazmorra y estadísticas.
`Est_Partida` conserva resúmenes de salas como diccionarios. `Partida` contiene
objetos `Evento` para el detalle de acciones de combate, con atributos privados.
Los reportes finalizados conservan sus eventos anteriores; `combates.csv` permite
recuperarlos al cargar. Los resúmenes y los turnos no se suman dos veces.
`PersistenciaCSV` guarda y reconstruye los datos mediante Pandas.

## Relaciones principales

| Origen | Destino | Relación y cantidad | Correspondencia con el código |
| --- | --- | --- | --- |
| Partida | Heroe | Asociación, 0..1 actual | `__heroe` |
| Partida | Mazmorra | Asociación, 0..1 actual y 0..* anteriores | `__mazmorra` y `__exploraciones` |
| Partida | GestionHeroes | Composición, 1 | `__gestor`, creado por Partida |
| Partida | PersistenciaCSV | Composición, 1 actual | `__archivos`, sustituido al elegir guardado |
| Partida | Est_Partida | Asociación, 1 actual y 0..* anteriores | `__estadisticas` y `__exploraciones` |
| Partida | Evento | Composición, 0..* | `__eventos` y colecciones de reportes anteriores |
| GestionHeroes | Heroe | Agregación, 0..* | `__heroes`; recibe héroes ya creados |
| Heroe | Item | Agregación, 0..* | `__inventario` |
| Mazmorra | Sala | Composición, 10..* | `__salas`, creadas dentro de la mazmorra |
| SalaMonstruo | Monstruo | Dependencia | Genera un encuentro temporal; no almacena un enemigo permanente |
| Sala | Heroe | Dependencia | Contrato aplicar_efecto(heroe) |
| Heroe y Monstruo | Entre sí | Dependencias | Ataques y habilidades reciben al oponente |
| Item | Heroe | Dependencia | Parámetro de `aplicar_efecto` |
| Est_Partida | Sala y Heroe | Dependencias | Recibe parámetros para registrar y presentar resultados |

Una propiedad de solo lectura que devuelve una lista no la vuelve inmutable:
por ejemplo, `inventario` permite `append` y `remove`. La composición de salas
expresa quién las crea y reinicia; no afirma que Python borre objetos mientras
existan otras referencias.

Pandas y Matplotlib son bibliotecas utilizadas por métodos; no son clases propias.
Los reportes y gráficos están en `Partida`; el ranking está en `GestionHeroes`.
No existe una clase `ReporteGrafico`.
`vic_clase` y las funciones `pedir_opcion`, `usar_consumible`, `generarMonstruo` e
`iniciarcombate` y `registrar_evento` están fuera de las clases y por eso no aparecen como tales.
`Evento` representa acciones del combate; los diccionarios de los resúmenes por
sala mantienen su función independiente para las métricas. El historial por turno
se consulta en la opción 11. Los guardados anteriores sin ese detalle siguen
cargando y no reciben acciones históricas inventadas.

Los archivos de `docs/uml/` pertenecen al diseño anterior del Hito 1 y contienen
propuestas. Para describir el código actual, usar estas láminas de `docs/uml-actual/`.
