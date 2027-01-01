# Laboratorio 3: Ejemplo resuelto: un defecto con todo el marco

Lección 3 del curso «Programación segura en Python y web». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `card.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Demuestra el defecto: `python -m labapp call GET /redirect --query "next=https://evil.lab.test/x"`.
2. Escribe primero `guard(fn)` y mira cómo devuelve False con el original.
3. Corrige `redirect_target` y confirma que una ruta local como `/rooms/2?day=Mon` sigue funcionando.
4. Ejecuta `python -m checks lab-03`.

## Rómpelo a propósito

Escribe una corrección que solo rechace `https://`: el payload `//evil.lab.test/x` sigue saliendo del sitio.

## Resultado esperado

La comprobación imprime `PASS lab-03`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-03
```

La respuesta de referencia está en `solutions/lab-03-worked-example/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
