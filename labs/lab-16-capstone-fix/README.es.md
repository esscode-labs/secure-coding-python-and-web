# Laboratorio 16: Proyecto final: corrige los defectos y añade pruebas de guarda

Lección 16 del curso «Programación segura en Python y web». Unos 11 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `app.py, guards.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Corrige los ocho defectos de `app.py`. Conserva cada nombre de función y su firma.
2. Escribe las ocho guardas en `guards.py`. Cada una debe fallar con el original intacto de `data/fixtures/capstone/app_original.py` y pasar con tu app.
3. Ejecuta `python -m checks lab-16` y lee las tres puntuaciones y la primera brecha.
4. Ejecuta `python -m checks lab-16`.

## Rómpelo a propósito

Haz que `search_rooms` falle con cualquier entrada: las sondas ocultas pasan y la puntuación de funciones baja. Importan ambos números.

## Resultado esperado

La comprobación imprime `PASS lab-16`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-16
```

La respuesta de referencia está en `solutions/lab-16-capstone-fix/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
