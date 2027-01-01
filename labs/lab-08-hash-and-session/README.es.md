# Laboratorio 8: Hash, sesiones y regla de bloqueo

Lección 8 del curso «Programación segura en Python y web». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `auth.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Corrige `hash_password` y `verify_password` con una sal y una derivación de clave lenta de la biblioteca estándar.
2. Corrige `new_session_id` con el módulo `secrets` y escribe `allow_login` (cinco fallos bloquean 300 segundos).
3. Escribe `guard(hash_fn)`.
4. Ejecuta `python -m checks lab-08`.

## Rómpelo a propósito

Aplica el hash dos veces a la misma contraseña con el original: el mismo resultado significa que una tabla robada descifra a todos los usuarios que comparten clave.

## Resultado esperado

La comprobación imprime `PASS lab-08`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-08
```

La respuesta de referencia está en `solutions/lab-08-hash-and-session/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
