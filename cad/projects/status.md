# Status de proyectos (Jarvis)

Última actualización: 2026-11-22 (20:30 UTC). Los porcentajes se calculan con conteos reales (hechos / requeridos); donde no hay conteo se marca "sin dato" y no se inventa.

## molde puño (Jaime, sesión "molde puño")
| Punto | Avance | Base |
|---|---|---|
| Planos (dibujo de 35 hojas) | **0 % aprobado** (0/35). Auditadas 3 (hojas 2, 3, 4): las 3 rechazadas. 32 sin auditar | Auditor, 2026-11-20 |
| Vistas explosionadas | Sin dato. Hay un explosionado (hoja 2, 26 elementos) con 8 globos de 26 | Auditor |
| BOM | Sin dato. Tabla de 26 elementos con Material vacío en 2 filas y Título 2 vacío en 14 | Auditor |
| Materiales asignados | Sin dato global; hay inconsistencias en notación (1018/1045) | Auditor |
| Tornillería | Sin dato | |
| Sistema de botado | Sin dato (el Part Studio parteBotado tiene planos de piezas en hojas 7-26 según Jaime) | |
Estado de la sesión: Jaime idle y desconectado de la Mac desde 2026-11-20 20:10 UTC. Sin avance en 2 días.

## molde escoba (sesión "molde escoba", trabajando con Mike hoy)
| Punto | Avance | Base |
|---|---|---|
| Tornillería | **130 tornillos colocados** en parte botado (114 + 16 en sliders, contados por API); sliders completos (4 x 3/8-16 x 2.75 por slider, relación Cerrado). Part 12 tiene 6 roscas 1/4-20 por slider sin pieza que las use (tapa no modelada). Total requerido: sin dato, no hay % real | Sesión escoba, 2026-11-22 |
| Materiales asignados | **47 de 140 piezas = 34 %** (contado por API) | Sesión escoba |
| Sistema de botado, planos, explosionados, BOM | Sin medir todavía | |
Riesgos: largos de tornillos de placa botadores (1.5) y porta cavidades (1) elegidos por geometría sin verificar profundidad de rosca; relaciones Cerrado nuevas sin revisar en pantalla (también los sliders). Antes: largo de tornillos de la placa botadores elegido sin verificar profundidad de rosca; relaciones Cerrado no verificadas en pantalla.
Trabaja en la rama Claude-cambios de Onshape, sin tocar Main.

## Incidente 2026-11-20 a 2026-11-22
- La app de Claude en la Mac se reinició el 20-nov: las sesiones de Remote Control (Jaime anterior, Jarvis_SolidCraft, etc.) quedaron offline. Mis mensajes a la sesión muerta figuraban como "delivered" pero nadie los leyó.
- Las sesiones locales de la Mac no pueden hacerme send_message (mi sesión es de la nube); yo debo LEER sus conversaciones con list_events.
- Se abrió un "molde puño" nuevo (Claude Desktop). Nuevo canal: Jarvis -> auditor -> Jaime, y Jarvis lee las conversaciones.
- Entorno pc-fusion ya no aparece en list_environments; hay uno nuevo `MacBook-Pro-de-Miguel:fusion360:8653`. Revisar cad/workers.md.
