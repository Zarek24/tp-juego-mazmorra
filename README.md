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
- El combate comparte ataque, poción y huida; mantiene los números originales
  de las opciones y las habilidades del mago.
- Los límites de vida y maná se controlan en sus setters, sin repetirlos en
  cada efecto. Los datos usados solo por su propia clase, como las rutas y
  los máximos del reporte, no necesitan propiedades públicas.

Esta rama sigue siendo un avance: aún faltan las clases abstractas,
el polimorfismo solicitado, la persistencia y los gráficos del trabajo final.
