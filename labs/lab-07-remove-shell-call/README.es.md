# Laboratorio 7: Quita la llamada al shell y el cargador inseguro

Lección 7 del curso «Programación segura en Python y web». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `convert.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Aquí no se inicia ningún programa real: `labapp/fakeshell.py` solo registra lo que se habría iniciado. Llama a `python -m labapp call POST /thumb --body '{"name": "x.png; cat notes.txt"}'`.
2. Corrige `make_thumbnail` (valida el nombre y pasa una lista de argumentos) y `load_prefs` (JSON, solo claves conocidas).
3. Escribe `guard(thumb_fn, prefs_fn)`; el canario de `labapp/canary.py` muestra si un cargador ejecutó código.
4. Ejecuta `python -m checks lab-07`.

## Rómpelo a propósito

Valida el nombre con un filtro que quita `;` y conserva el texto del shell: `&&` y un salto de línea siguen iniciando un segundo programa.

## Resultado esperado

La comprobación imprime `PASS lab-07`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-07
```

La respuesta de referencia está en `solutions/lab-07-remove-shell-call/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
