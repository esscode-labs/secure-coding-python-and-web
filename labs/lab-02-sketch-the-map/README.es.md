# Laboratorio 2: Dibuja el mapa en una página

Lección 2 del curso «Programación segura en Python y web». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `map.json`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Lee `python -m labapp routes`, abre `labapp/vulnerable.py` y busca adónde llega cada entrada.
2. Rellena `map.json`: al menos tres activos, dos límites de confianza y una fila por ruta que recibe entradas.
3. Nombra el destino, la clase de error y un control en cada fila.
4. Ejecuta `python -m checks lab-02`.

## Rómpelo a propósito

Pon a `/files` la clase `sql-injection` y lee el mensaje: una clase equivocada es una imagen equivocada del código.

## Resultado esperado

La comprobación imprime `PASS lab-02`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-02
```

La respuesta de referencia está en `solutions/lab-02-sketch-the-map/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
