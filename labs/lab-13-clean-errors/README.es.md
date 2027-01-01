# Laboratorio 13: Errores limpios y registros sin secretos

Lección 13 del curso «Programación segura en Python y web». Unos 8 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `errors.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Mira la fuga: `python -m labapp call GET /files --query "name=nothing.txt"` muestra el texto de la excepción.
2. Corrige `error_response`, `login_message` y `redact` como indica el docstring.
3. Escribe `guard(resp_fn)`.
4. Ejecuta `python -m checks lab-13`.

## Rómpelo a propósito

Devuelve el mismo texto 500 para todos los errores: un archivo ausente se vuelve 500 y nadie distingue un error del usuario de un fallo.

## Resultado esperado

La comprobación imprime `PASS lab-13`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-13
```

La respuesta de referencia está en `solutions/lab-13-clean-errors/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
