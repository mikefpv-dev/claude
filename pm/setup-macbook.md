# Optimus en tu MacBook (entorno local)

Analogía: hasta ahora Optimus trabajaba en una oficina prestada (la nube). Esta guía
le arma su oficina propia en tu MacBook, junto a Jarvis y sus workers CAD.

> Esta guía NO se ha probado todavía en la MacBook. Los pasos son los esperados; si algo
> no coincide con lo que ves en pantalla, avísale a Optimus o a Claude y se ajusta.

## 0. Antes de empezar
- Claude Code instalado en la MacBook y sesión iniciada.
- Acceso al repo `mikefpv-dev/claude` (GitHub).
- Los conectores de Notion y Gmail activos en tu cuenta de Claude.

## 1. Traer el repo
```bash
git clone https://github.com/mikefpv-dev/claude.git ~/optimus
cd ~/optimus
```
Optimus ya está en la rama principal del repo (`claude/nice-fermat-5lbkl1`, la predeterminada en GitHub),
así que no hace falta cambiar de rama. Para recibir cambios futuros: `git pull`.

## 2. Abrir a Optimus
Dentro de `~/optimus`, abre Claude Code y pídele: "usa al agente optimus". Su definición está en
`.claude/agents/optimus.md`.

## 3. Telegram (ahora sí funciona, porque corre en tu equipo)
1. En Claude Code ejecuta `/telegram:configure <token>` con el token de tu bot.
2. Reinicia la sesión; escríbele al bot; aprueba el código con `/telegram:access pair <código>`.
3. Bloquea con `/telegram:access policy allowlist`.
4. Recomendado: revoca el token que se pegó en el chat de la nube (@BotFather → `/revoke`) y usa uno nuevo.

## 4. Reportes locales (8:00 y 16:00, hora de Zapopan)
Mientras Optimus viva en la nube hay dos tareas programadas ("Optimus reporte AM / PM").
Al mudarlo a la Mac:
1. Crea dos tareas programadas locales en Claude Code (lunes a viernes, 8:00 y 16:00) con el mismo
   texto que las de la nube, pero ya con Telegram disponible para avisarte.
2. **Desactiva las de la nube** para no recibir reportes duplicados.
Nota: una tarea local solo corre si la MacBook está encendida y despierta a esa hora.

## 5. Coordinación con Jarvis
Jarvis y sus workers (Fusion, Onshape, Blender, SolidCraft, BambuLab) ya viven en la MacBook y la PC.
Optimus pide trabajo de diseño a Jarvis; Jarvis lo reparte. Optimus nunca despacha a los workers directamente.

## 6. Fuente de verdad
Notion. Optimus no guarda el estado de los proyectos en sus archivos; solo contexto estable en `pm/projects/`.
