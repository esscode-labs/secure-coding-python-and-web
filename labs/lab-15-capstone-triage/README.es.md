# Laboratorio 15: Proyecto final: triaje con un mapa de amenazas

Lección 15 del curso «Programación segura en Python y web». Unos 10 minutos. Trabaja en esta carpeta y ejecuta los comandos desde la raíz del playground. Nada aquí usa la red. Todos los datos son sintéticos (la ficticia Juniper Row Bookings). La app del laboratorio es vulnerable a propósito: úsala solo aquí, en tu propio equipo, y no apuntes nada de lo que aprendas a un sistema que no sea tuyo.

## Tarea

Editas: `triage.json`. Lee primero el docstring del inicio del archivo: contiene las reglas.

1. Lee `labs/lab-16-capstone-fix/app.py` como revisor. Tiene ocho defectos sembrados y tres funciones seguras.
2. Rellena `triage.json`: activos y un hallazgo por defecto, primero el de mayor impacto.
3. Ejecuta la comprobación. Rechaza falsas alarmas y un orden que pone la facilidad antes que el impacto.
4. Ejecuta `python -m checks lab-15`.

## Rómpelo a propósito

Pon `error_response` primero porque es la más fácil: la comprobación pide orden por impacto.

## Resultado esperado

La comprobación imprime `PASS lab-15`. Si falla, nombra lo primero que difiere y da una pista.

## Compruébalo

```
python -m checks lab-15
```

La respuesta de referencia está en `solutions/lab-15-capstone-triage/`: ábrela cuando la comprobación pase. Cada regla de aquí es una regla del curso que puedes probar; es una decisión didáctica, no un estándar.
