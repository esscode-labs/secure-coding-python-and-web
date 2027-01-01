# Laboratorio 12: Reemplaza un token casero y un código adivinable

Lección 12 del curso «Programación segura en Python y web». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `tokens.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Falsifica un token para el original: base64 de `2:99999999`. Lo acepta.
2. Reescribe `make_token` y `read_token` con un HMAC, una caducidad y una lista de claves que admita rotación.
3. Reemplaza el código de restablecimiento con `secrets` y guarda solo su resumen. Escribe `guard(read_fn)`.
4. Ejecuta `python -m checks lab-12`.

## Rómpelo a propósito

Quita la clave vieja de la lista tras rotar y lee un token viejo: debe dejar de funcionar.

## Resultado esperado

La comprobación imprime `PASS lab-12`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-12
```

La respuesta de referencia está en `solutions/lab-12-replace-homemade-token/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
