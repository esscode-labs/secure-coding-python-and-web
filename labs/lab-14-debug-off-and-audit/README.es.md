# Laboratorio 14: Auditoría de ajustes y versiones fijadas

Lección 14 del curso «Programación segura en Python y web». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `audit.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Escribe `check_settings`: cinco códigos para cinco ajustes inseguros.
2. Escribe `check_pins` para un texto de requisitos y los avisos inventados de la comprobación.
3. Escribe `guard(check_fn)` para que falle con una auditoría que no informa nada.
4. Ejecuta `python -m checks lab-14`.

## Rómpelo a propósito

Compara versiones como texto: `2.9.0` parece más nueva que `2.10.0`.

## Resultado esperado

La comprobación imprime `PASS lab-14`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-14
```

La respuesta de referencia está en `solutions/lab-14-debug-off-and-audit/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
