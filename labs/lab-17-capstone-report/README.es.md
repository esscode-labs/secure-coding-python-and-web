# Laboratorio 17: Proyecto final: repite la prueba y escribe la nota de riesgos

Lección 17 del curso «Programación segura en Python y web». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `risk-note.md`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Ejecuta de nuevo `python -m checks lab-16` y copia sus tres números.
2. Rellena los cinco encabezados de `risk-note.md`. Las líneas de la repetición deben coincidir con una ejecución nueva.
3. Ejecuta `python -m checks lab-17`. Rechaza palabras como garantizado y una nota sin riesgo residual.
4. Ejecuta `python -m checks lab-17`.

## Rómpelo a propósito

Escribe una nota que diga que la app es totalmente segura: la comprobación la rechaza. Una nota honesta dice qué puede seguir fallando.

## Resultado esperado

La comprobación imprime `PASS lab-17`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-17
```

La respuesta de referencia está en `solutions/lab-17-capstone-report/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
