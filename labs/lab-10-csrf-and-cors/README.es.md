# Laboratorio 10: Tokens CSRF, cookies y reglas entre orígenes

Lección 10 del curso «Programación segura en Python y web». Unos 9 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `web.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Lee los cuatro originales de `web.py`: un token constante, una comprobación que solo mira la presencia, una cookie sin atributos y un origen reflejado.
2. Corrige cada uno como indica el docstring.
3. Escribe `guard(verify_fn, cors_fn)`.
4. Ejecuta `python -m checks lab-10`.

## Rómpelo a propósito

Envía el origen `https://app.lab.test.evil.test` a tu `cors_headers`: una coincidencia por prefijo lo deja pasar, una exacta no.

## Resultado esperado

La comprobación imprime `PASS lab-10`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-10
```

La respuesta de referencia está en `solutions/lab-10-csrf-and-cors/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
