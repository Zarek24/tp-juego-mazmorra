# UML — Las Criptas de Aurora — Hito 1

[Descargar o abrir el PDF de las seis láminas](uml/UML-Hito1.pdf).

Las láminas 1 a 3 representan el código actual de la rama `avances/trabajo-final`.
Las láminas 4 a 6 son el diseño previsto para la entrega final y **todavía no
están implementadas**. Insertar ambas partes en el informe con esos títulos.

## Cómo leerlo

- **Azul:** clase implementada. **Ámbar:** clase prevista o existente a modificar.
- `-` indica atributo privado; `+` indica operación pública.
- `«abstracta»` indica una clase que no se instancia directamente.
- Triángulo vacío: herencia; apunta hacia la clase base.
- Rombo lleno: composición; se sitúa en el objeto que contiene las partes.
- Flecha: asociación navegable; línea discontinua: dependencia de uso.
- `0..1`: opcional; `1`: exactamente uno; `0..*`: ninguno o varios;
  `10..*`: al menos diez salas, incluida la salida.

Los tipos se deducen del código, que no usa anotaciones de tipos. Se muestran
los atributos privados definidos por cada clase y sus métodos de comportamiento.
Los constructores y el detalle de getters/setters se omiten en las imágenes
para no saturarlas; las propiedades públicas se enumeran en un compartimento
separado. El [Mermaid completo del modelo actual](clases.mmd) incluye los
constructores. Cada subclase hereda los atributos de su clase base, no necesita
repetirlos dentro de su rectángulo.

## 1. Control y exploración — implementado

![Control y exploración](uml/01-control-exploracion.png)

[SVG para ampliar sin perder calidad](uml/01-control-exploracion.svg)

`Partida` inicia sin héroe y sin mazmorra (`None`). Al elegir personaje y
dificultad, guarda referencias a los objetos creados. Las estadísticas y el
registro de héroes se crean al construir la partida. Cada mazmorra crea sus
propias salas. El historial contiene diccionarios; no contiene instancias de
la clase propuesta `Evento`.

## 2. Héroes — implementado

![Héroes](uml/02-heroes.png)

[SVG](uml/02-heroes.svg)

`Heroe` exige implementar `habilidad_especial(enemigo)`. Guerrero, Picaro y
Mago la redefinen. El combate utiliza ese contrato sin preguntar el rol para
seleccionar la habilidad. Solo Mago incorpora los atributos privados de maná.

## 3. Ítems — implementado

![Ítems](uml/03-items.png)

[SVG](uml/03-items.svg)

`Item` exige implementar `aplicar_efecto(heroe)`. Las cinco subclases aplican
sus efectos. `consumible` distingue lo que se gasta al usarlo del equipo que
se aplica al comprar. El héroe mantiene referencias a los ítems del inventario.

## Relaciones entre las láminas implementadas

| Origen | Relación navegable hacia | Cantidad en el destino | Motivo |
| --- | --- | --- | --- |
| Partida | Heroe | 0..1 | Héroe activo |
| Partida | Mazmorra | 0..1 | Mazmorra actual |
| Partida | GestionHeroes | 1 | Gestor del registro |
| Partida | Est_Partida | 1 actual; 0..* anteriores | Reportes de exploraciones |
| GestionHeroes | Heroe | 0..* | Lista de registrados |
| Heroe | Item | 0..* | Inventario |
| Mazmorra | Sala | 10..* | Composición: crea y reemplaza sus salas |
| Item | Heroe | Parámetro de operación | Dependencia para aplicar efectos |
| Mazmorra | Heroe | Parámetro de operación | Dependencia durante la exploración |
| Est_Partida | Sala y Heroe | Parámetros de operaciones | Consulta datos para registrar y reportar |

Las listas actuales permiten compartir referencias; no representan una
composición estricta en el inventario o en el registro de héroes. Las relaciones
con el reporte representan referencias, no persistencia en disco.

## 4. Salas polimórficas — diseño previsto

![Salas previstas](uml/04-salas-previstas.png)

[SVG](uml/04-salas-previstas.svg)

Se propone convertir `Sala` en abstracta y trasladar los efectos que hoy
resuelve `Mazmorra` a cada subclase. `Mazmorra` seguirá componiendo las salas.
La decisión de construir un tipo de sala podrá utilizar una fábrica; la
aplicación de su efecto se resolverá por polimorfismo.

## 5. Monstruos polimórficos — diseño previsto

![Monstruos previstos](uml/05-monstruos-previstos.png)

[SVG](uml/05-monstruos-previstos.svg)

Los diccionarios actuales se reemplazarían por objetos `Monstruo` con vida y
ataque encapsulados. Cada subclase redefiniría su ataque. Se conservan nombres
de los enemigos del programa (Gato, Payaso, Zombie y Leviatan) en lugar de
introducir otros personajes. `SalaMonstruo` podrá mantener 0..1 enemigo.

## 6. Persistencia y reportes — diseño previsto

![Persistencia y reportes previstos](uml/06-persistencia-prevista.png)

[SVG](uml/06-persistencia-prevista.svg)

Se propone trasladar la función de combate a `Combate`, reemplazar los
registros de eventos por objetos `Evento`, y agregar `PersistenciaCSV` y
`ReporteGrafico`. `PersistenciaCSV` utilizaría Pandas para guardar y reconstruir
el estado. El diseño de las columnas está en [la base del Hito 1](hito1.md).

Este diseño no modifica el código ni afirma que guardar/cargar o generar
gráficos ya funcione. Debe ajustarse si cambia el alcance acordado con el docente.

## Archivos para el informe

- PDF: las seis láminas reunidas.
- PNG: imágenes para insertar en Word. Ampliarlas en pantalla o usar páginas
  horizontales para los diagramas de mayor anchura.
- SVG: formato vectorial para ampliar o insertar en versiones de Word compatibles.
- DOT: fuentes editables de las imágenes para Graphviz.
- Mermaid: fuente del modelo actual, con todos los constructores.
