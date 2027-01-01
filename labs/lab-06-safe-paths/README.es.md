# Laboratorio 6: Rutas seguras y reglas de subida

Lección 6 del curso «Programación segura en Python y web». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `files.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Lee un archivo por nombre: `python -m labapp call GET /files --query "name=poster.txt"` y prueba `name=../../labs/lab-06-safe-paths/files.py`.
2. Corrige `read_attachment` con una ruta resuelta y una comprobación de prefijo, y `save_upload` con lista de extensiones, límite de tamaño y un nombre generado por el servidor.
3. Escribe `guard(read_fn, base_dir, private_path)`.
4. Ejecuta `python -m checks lab-06`.

## Rómpelo a propósito

Comprueba el prefijo con un `startswith` de texto sobre una ruta sin resolver: un nombre con `..` lo rodea.

## Resultado esperado

La comprobación imprime `PASS lab-06`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-06
```

La respuesta de referencia está en `solutions/lab-06-safe-paths/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
