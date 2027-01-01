# Laboratorio 11: Peticiones salientes con lista de permitidos

Lección 11 del curso «Programación segura en Python y web». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `preview.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Lee `data/fakenet.json`: ¿qué nombres apuntan hacia dentro? Luego mira cómo el original sigue un redirect a la página de la intranet.
2. Corrige `fetch_preview`: esquema, lista de hosts, dirección resuelta y las mismas comprobaciones en cada salto de redirect.
3. Escribe `guard(fn)`: lee `net.requested` para ver qué se pidió de verdad.
4. Ejecuta `python -m checks lab-11`.

## Rómpelo a propósito

Valida solo la primera URL: `http://docs.lab.test/go` está permitida y luego redirige a la intranet.

## Resultado esperado

La comprobación imprime `PASS lab-11`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-11
```

La respuesta de referencia está en `solutions/lab-11-outbound-allowlist/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
