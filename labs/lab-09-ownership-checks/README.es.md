# Laboratorio 9: Comprobaciones de propiedad y de rol

Lección 9 del curso «Programación segura en Python y web». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `bookings.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Lee la reserva de otro miembro: `python -m labapp call GET /bookings/1 --user 2`. Ben no debería verla.
2. Corrige `get_booking`, `cancel_booking` y `list_bookings` con la matriz de roles al inicio del archivo.
3. Escribe `guard(get_fn, cancel_fn, conn)`.
4. Ejecuta `python -m checks lab-09`.

## Rómpelo a propósito

Añade la comprobación solo a `get_booking`: `cancel_booking` es una segunda puerta a la misma sala.

## Resultado esperado

La comprobación imprime `PASS lab-09`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-09
```

La respuesta de referencia está en `solutions/lab-09-ownership-checks/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
