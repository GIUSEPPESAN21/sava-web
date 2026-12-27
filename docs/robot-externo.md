# Disparo externo del robot que mantiene activas las apps

## Por qué

Streamlit Community Cloud duerme una app tras **12 horas sin visitas**. El robot
(`.github/workflows/mantener-activas.yml`) está programado cada hora, pero GitHub no
garantiza las corridas programadas: entre el 5 y el 9 de diciembre de 2026 ejecutó solo
8 de unas 90 por repositorio, y hubo 12,3 horas seguidas sin corrida programada.

La solución es que un servicio externo **dispare el robot** cada hora por la API de GitHub.
Las corridas disparadas así (`workflow_dispatch`) no se pierden como las programadas.
El cron de GitHub se queda como respaldo.

## Paso 1. Token de GitHub (solo para disparar el robot)

1. GitHub → Settings → Developer settings → Fine-grained tokens → **Generate new token**.
2. Nombre: `cron-robot-apps`. Vence en: 1 año (anota la fecha para renovarlo).
3. Repository access: **Only select repositories** → `sava-web` y `OlaTata-Inventory`.
4. Permissions → Repository permissions → **Actions: Read and write**. Nada más.
5. Copia el token. No lo pegues en chats ni en el código.

Con ese permiso el token solo puede correr y ver flujos; no puede leer ni cambiar el código.

## Paso 2. Tareas en cron-job.org (gratis)

Crea **dos** tareas, una por robot, intercaladas para que haya visita cada media hora:

| Campo | Tarea 1 (sava-web) | Tarea 2 (OlaTata-Inventory) |
|---|---|---|
| URL | `https://api.github.com/repos/GIUSEPPESAN21/sava-web/actions/workflows/mantener-activas.yml/dispatches` | `https://api.github.com/repos/GIUSEPPESAN21/OlaTata-Inventory/actions/workflows/mantener-activas.yml/dispatches` |
| Horario | Cada hora, minuto 8 | Cada hora, minuto 38 |

En ambas, en **Advanced**:

- Request method: `POST`
- Headers:
  - `Authorization: Bearer <el token>`
  - `Accept: application/vnd.github+json`
  - `X-GitHub-Api-Version: 2022-11-28`
  - `Content-Type: application/json`
- Request body: `{"ref":"main"}`
- Notificaciones: activar aviso por correo si falla.

Respuesta correcta: **HTTP 204** (sin contenido). Un 401 o 403 significa token vencido o
sin el permiso de Actions; un 404, URL mal escrita.

## Paso 3. Comprobar

En GitHub → pestaña **Actions** del repo deben aparecer corridas "workflow_dispatch" cada
hora. Si el robot encuentra una app caída o una página que no carga, la corrida queda en verde
con un aviso amarillo y la lista en su resumen (desde el 27 dic 2026, para no llenar el correo
con "Run failed"). Los otros robots siguen despertando las apps.

## Recordatorio

Si cambias `tools/despertar_apps.py` en un repo, copia el mismo archivo al otro: los dos
robots deben vigilar lo mismo.

Hay dos copias extra del robot, sin disparo externo, en `GIUSEPPESAN21/GIUSEPPESAN21`
(minuto 8) y `GIUSEPPESAN21/dev-workflow-badges` (minuto 38). Esas copias usan siempre el
script de `sava-web`, así que no hay que copiarles nada.

Todos los robots terminan con un paso que vuelve a activar su propio flujo, para que GitHub
no los desactive tras 60 días sin commits en el repo.
