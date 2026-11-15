# Base para el Hito 1 — Las Criptas de Aurora

## Alcance de esta versión

Juego ejecutable en consola con héroes, habilidades, inventario, tienda,
mazmorra con dificultad progresiva, combate, experiencia, reportes e historial
en memoria. La versión incorpora encapsulamiento, clases abstractas, herencia,
polimorfismo y composición. No necesita dependencias externas: utiliza `random`
y `abc`, que forman parte de Python.

El documento del curso exige para el Hito 1 un avance ejecutable de al menos
el 50 % del código final, clases con atributos privados, avance del Word,
UML casi completo y diseños de reportes, gráficos y archivos Excel/CSV.
No fija un porcentaje por funcionalidad. Esta versión es la base de código
del avance; el cumplimiento del porcentaje debe contrastarse con el alcance
final acordado con el docente, no con la cantidad de líneas.

Pandas no es necesario para ejecutar este avance. El caso del curso sí lo
solicita para la persistencia final. Aquí se diseña esa persistencia, pero no
se afirma que esté implementada.

## Funcionalidades que se pueden demostrar

1. Crear Guerrero, Picaro o Mago; editar su nombre y eliminarlo del registro.
2. Consultar estado e inventario y comprar cinco tipos de ítems.
3. Explorar mazmorras de 11, 15 o 20 salas, con una salida garantizada.
4. Elegir caminos y resolver descanso, trampa, tesoro y combate.
5. Ejecutar habilidades distintas mediante el mismo método abstracto.
6. Usar consumibles dentro y fuera del combate; ganar oro y experiencia.
7. Subir de nivel y mantener vida y maná dentro de sus límites.
8. Finalizar por salida, derrota o retirada y mostrar el reporte.
9. Regenerar la mazmorra con salas nuevas, posición cero y estado inicial.
10. Consultar estadísticas e historial desde la opción 4 del menú principal.
    Se conservan durante la ejecución actual y se pierden al cerrar.

## Modelo actual para el informe

- `Partida`: coordina menús y conserva referencias al héroe activo, mazmorra,
  gestor, estadísticas y exploraciones realizadas.
- `Heroe` (abstracta): atributos comunes, inventario, experiencia y estadísticas
  acumuladas. Exige `habilidad_especial(enemigo)`.
- `Guerrero`, `Picaro`, `Mago`: implementan sus habilidades. El Mago añade maná
  y curación. El Picaro redefine su ataque normal con críticos.
- `Item` (abstracta): datos comunes y contrato `aplicar_efecto(heroe)`.
- `PocionVida`, `PocionMana`, `ElixirFuerza`, `Arma`, `Armadura`: efectos propios.
- `GestionHeroes`: registro, listado, edición y eliminación.
- `Mazmorra`: crea y contiene las salas y resuelve la exploración.
- `Sala`: número, tipo, dificultad y estado de visita.
- `Est_Partida`: acumuladores, historial de salas y reporte de una exploración.

Todos los atributos de instancia tienen almacenamiento privado con `__`.
Las propiedades públicas exponen los datos necesarios; los setters de vida y
maná limitan sus valores. Las listas devueltas por propiedades son mutables.

Los monstruos aún son diccionarios, no clases. Generación de enemigos, combate
y selección de consumibles son funciones independientes. No presentar estas
funciones como clases en el UML actual.

El archivo `clases.mmd` representa las clases implementadas, no las futuras.
`UML.md` reúne las imágenes del modelo actual y las propuestas para el final.
Usa `-` para atributos privados y `+` para propiedades y métodos públicos.

## Diseño de reportes y gráficos

| Reporte o métrica | Situación actual | Gráfico previsto |
| --- | --- | --- |
| Sala con mayor daño | Calculado en el reporte | Barras de daño por sala |
| Monstruo que más daño produjo | Calculado por combate | Barras de los 5 más difíciles |
| Tesoro más valioso | Solo considera salas de tesoro | Barras de oro por sala |
| Salas exploradas | Incluye la salida visitada | Pastel de tipos de sala |
| Victorias por clase | Porcentaje de combates ganados; incluye huidas en el denominador | Barras por clase |
| Nivel final | Mostrado junto al héroe | Barras de nivel por partida |
| Oro ganado | Calculado en la exploración | Histograma por partida |
| Consumibles usados | Incluye combate y exploración | Barras por tipo, pendiente del desglose |
| Vida final por sala | Registrada en el historial | Línea de evolución de vida |

Los gráficos están diseñados, todavía no se generan. El máximo daño por sala
usa el daño acumulado del combate, aunque se haya curado el héroe dentro del
mismo. En trampas usa la pérdida efectiva de vida. El historial registra una
fila por sala; el detalle de cada turno de combate queda pendiente.

## Diseño previsto de CSV

Los campos siguientes son un diseño para la entrega final. Los archivos aún
no se escriben ni cargan y sus identificadores se incorporarán al implementar
persistencia. Los nombres son claves de columnas, no atributos actuales.

| Archivo | Columnas propuestas |
| --- | --- |
| `heroes.csv` | id_heroe, nombre, clase, vida, vida_max, mana, mana_max, ataque, defensa, oro, nivel, exp, exp_necesaria, critico, partidas_jugadas, total_salas, total_oro, ultimo_resultado |
| `mazmorras.csv` | id_mazmorra, id_partida, num_salas, pos_actual, completada, dificultad |
| `salas.csv` | id_mazmorra, numero, tipo, dificultad, visitada |
| `items.csv` | id_item, id_heroe, clase_item, nombre, valor, consumible, equipado |
| `partidas.csv` | id_partida, id_heroe, id_mazmorra, estado, salas_exp, oro_total, items_uso, max_dano_s, sala_max_dano, max_tesoro, monst_dificil, max_dano_m |
| `eventos.csv` | id_partida, orden, sala, tipo, resultado, vida_final, oro_ganado, danio, monstruo |
| `combates.csv` | id_partida, sala, turno, actor, accion, danio, vida_heroe, vida_monstruo, resultado |
| `rutas.csv` | id_mazmorra, orden, der, izq, der1, der2, izq1, izq2 |

Identificadores enteros positivos; referencias a héroes, partidas y mazmorras
existentes. Vida y maná entre cero y máximo; nivel mínimo 1; oro y contadores
no negativos. Maná y crítico vacíos si no corresponden al personaje. Estado de
partida: en_curso, salida, derrota o retirado. El equipo debe restaurarse sin
volver a sumar sus efectos. Guardar las rutas restantes permite reanudar la
mazmorra sin cambiar las escenas disponibles. Se validarán archivos y claves
antes de reemplazar el estado activo.

## Pendientes del trabajo final

- Persistencia con Pandas, carga inicial y reanudación de partidas.
- Clases de monstruos y salas con efectos/ataques polimórficos.
- Detalle histórico de turnos, eventos y consumibles por tipo.
- Ranking de héroes y gráficos.
- Revisar balance y requisitos de nomenclatura con el docente.

Para el Word del Hito 1 faltan las secciones del informe, las capturas,
la participación individual y la presentación del diseño. Este archivo es una
base técnica; no sustituye el informe Word ni certifica la evaluación.

## Verificación

`python -m unittest discover -s tests -v`

Incluye límites de atributos, abstracción, habilidades, consumibles, tienda,
combate, victoria, derrota, retirada, historial y regeneración de mazmorra.
