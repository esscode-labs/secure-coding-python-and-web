# Laboratorio 1: Ejecuta y reinicia la app del laboratorio

Lección 1 del curso «Programación segura en Python y web». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `tour.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Ejecuta `python -m labapp routes` y lee la tabla: ¿qué rutas escriben datos? ¿cuáles piden inicio de sesión?
2. Envía una petición: `python -m labapp call GET /rooms`. Luego `python -m labapp reset`: cada comando parte de una base nueva.
3. Escribe `in_scope(target)` (decide el host) y `risky_routes(routes)` en `tour.py`.
4. Ejecuta `python -m checks lab-01`.

## Rómpelo a propósito

Llama a `in_scope('http://localhost@example.test/')` con tu primera versión: el texto contiene `localhost` y el host es otro.

## Resultado esperado

La comprobación imprime `PASS lab-01`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-01
```

La respuesta de referencia está en `solutions/lab-01-run-and-reset/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
