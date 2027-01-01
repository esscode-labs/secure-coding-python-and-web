# Laboratorio 5: Codifica la salida según el contexto

Lección 5 del curso «Programación segura en Python y web». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `render.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Mira el defecto: `python -m labapp call GET /card --query "title=<script>alert(1)</script>"`.
2. Corrige `render_title` (contexto de texto) y `render_link` (contexto de atributo más comprobación del esquema).
3. Escribe `guard(title_fn, link_fn)` para los tres payloads del archivo.
4. Ejecuta `python -m checks lab-05`.

## Rómpelo a propósito

Codifica el título pero no la etiqueta del enlace: el segundo payload entra por la puerta que dejaste abierta.

## Resultado esperado

La comprobación imprime `PASS lab-05`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-05
```

La respuesta de referencia está en `solutions/lab-05-escape-output/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
