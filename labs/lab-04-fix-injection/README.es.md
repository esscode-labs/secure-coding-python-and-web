# Laboratorio 4: Corrige la inyección y escribe su prueba de guarda

Lección 4 del curso «Programación segura en Python y web». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `search.py`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Lanza el payload a mano: `python -m labapp call GET /search --query "q=zz%' UNION SELECT id,email,role FROM users --"`.
2. Escribe primero `guard(fn, conn)` y mira cómo devuelve False con el original.
3. Corrige `search_bookings`: un parámetro para el término y una lista de permitidos para `sort`.
4. Ejecuta `python -m checks lab-04`.

## Rómpelo a propósito

Busca `O'Brien` en el original: falla. Es el mismo defecto visto desde el otro lado.

## Resultado esperado

La comprobación imprime `PASS lab-04`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-04
```

La respuesta de referencia está en `solutions/lab-04-fix-injection/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
