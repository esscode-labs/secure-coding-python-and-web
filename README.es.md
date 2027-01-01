# Programación segura en Python y web: playground

Para usar con el curso. Datos sintéticos y una marca ficticia (Juniper Row Bookings); nada de aquí es una empresa, persona, paquete, clave o herramienta reales. Última revisión: enero de 2027 (mira `assets/owner-review.md` del curso para lo que no está verificado).

Repositorio de práctica del curso sobre los defectos web clásicos en Python: ves el código vulnerable, lo demuestras con una llamada a tu propia app de laboratorio, lo corriges, escribes una prueba de guarda y compruebas que nada se rompió. Incluye una pequeña app de reserva de salas **vulnerable a propósito** (`labapp/`), un shell de mentira, una red de mentira y diecisiete laboratorios. Cada laboratorio funciona **sin conexión** con la biblioteca estándar de Python: sin red, sin servidor, sin clave. pytest solo se usa para las pruebas de este repositorio.

## Reglas de juego

- Usa la app del laboratorio solo aquí, en tu propio equipo. Nunca apuntes lo que aprendas a un sistema que no sea tuyo o que no tengas permiso escrito para probar.
- La app del laboratorio es material didáctico defensivo. Cada «ataque» es una llamada a una función o a la app del laboratorio dentro del mismo proceso. Nada aquí abre un socket, inicia un programa real ni llega a otro host.
- Los secretos y contraseñas falsos son palabras inventadas (por ejemplo `demo-not-real-pw`). No reutilices nunca un valor de este repositorio como secreto real.
- Las reglas del curso (la matriz de roles, los códigos, el tiempo de bloqueo) son decisiones didácticas, no estándares de ningún framework.

## Empieza en 3 pasos

**GitHub Codespaces**
1. Pulsa «Use this template» y luego «Open in a codespace».
2. Espera a que se construya el contenedor (instala pytest solo).
3. En la terminal ejecuta `python -m checks all`. Deberías ver 17 líneas que empiezan con FAIL: los laboratorios aún no están hechos. Ese es el punto de partida.

**En local (Python 3.12 o superior)**
1. Clona el repositorio y abre la carpeta.
2. `python -m venv .venv`, actívalo y luego `pip install -r requirements.txt`.
3. Ejecuta `python -m checks all`.

## Cómo funciona

- `labs/lab-NN-slug/`: una carpeta por lección con un README (en inglés y en español) y el archivo inicial. Los comandos se ejecutan desde la carpeta raíz.
- `labapp/`: la app del laboratorio. `python -m labapp routes` lista las rutas, `python -m labapp call GET /search --query "q=sync"` envía una petición dentro de este proceso y `python -m labapp reset` recuerda que cada comando parte de una base sembrada nueva. `fakeshell.py` registra qué programas iniciaría una línea de comandos; `fakenet.py` es una red de mentira.
- `data/`: datos semilla, las páginas de la red de mentira y el original intacto del proyecto final.
- `solutions/`: las soluciones de referencia. Ábrelas solo después de intentarlo. El evaluador del proyecto final usa el original de `data/fixtures/capstone/`, así que deja la carpeta en su sitio.
- `checks/`: `python -m checks lab-04` imprime PASS o FAIL con una pista. `python -m checks all` comprueba todos los laboratorios. `--solutions` comprueba las soluciones de referencia. `python -m checks.capstone` imprime las tres puntuaciones del proyecto final.
- `tests/`: `pytest -q` prueba el propio repositorio: los archivos iniciales fallan con una pista, las soluciones pasan y el evaluador es estricto.

## Laboratorios

| Laboratorio | Lección | Carpeta | Editas |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-run-and-reset/` | `tour.py` |
| 02 | 2 | `labs/lab-02-sketch-the-map/` | `map.json` |
| 03 | 3 | `labs/lab-03-worked-example/` | `card.py` |
| 04 | 4 | `labs/lab-04-fix-injection/` | `search.py` |
| 05 | 5 | `labs/lab-05-escape-output/` | `render.py` |
| 06 | 6 | `labs/lab-06-safe-paths/` | `files.py` |
| 07 | 7 | `labs/lab-07-remove-shell-call/` | `convert.py` |
| 08 | 8 | `labs/lab-08-hash-and-session/` | `auth.py` |
| 09 | 9 | `labs/lab-09-ownership-checks/` | `bookings.py` |
| 10 | 10 | `labs/lab-10-csrf-and-cors/` | `web.py` |
| 11 | 11 | `labs/lab-11-outbound-allowlist/` | `preview.py` |
| 12 | 12 | `labs/lab-12-replace-homemade-token/` | `tokens.py` |
| 13 | 13 | `labs/lab-13-clean-errors/` | `errors.py` |
| 14 | 14 | `labs/lab-14-debug-off-and-audit/` | `audit.py` |
| 15 | 15 | `labs/lab-15-capstone-triage/` | `triage.json` |
| 16 | 16 | `labs/lab-16-capstone-fix/` | `app.py`, `guards.py` |
| 17 | 17 | `labs/lab-17-capstone-report/` | `risk-note.md` |

## Puntuación del proyecto final

El laboratorio 16 da tres números sobre 100: sondas ocultas (tus correcciones aguantan entradas que no viste), comprobaciones de funciones (nada útil se rompió) y calidad de las guardas (cada una de tus ocho pruebas de guarda falla con el original intacto y pasa con tu app). La solución obtiene 100/100/100. El laboratorio 17 comprueba la estructura de tu nota de riesgos y que sus números de repetición coincidan con una ejecución nueva.

## Límites honestos

- Las comprobaciones leen el código y los datos que les das. Ningún laboratorio toca un proyecto real, un servidor real ni un registro de paquetes real.
- Aprobar un laboratorio demuestra que trataste ese defecto en ese laboratorio. No vuelve seguro el código real.
- Los ajustes de hash, los atributos de cookie y las reglas entre orígenes de aquí son decisiones del curso para practicar. Revisa la guía actual de tu framework antes de copiar ninguna.
