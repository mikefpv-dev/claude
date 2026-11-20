# Registro de workers CAD

Fuente: `list_environments` (2026-11-19). Todos son entornos tipo *bridge* (agentes locales vía Remote Control).
Actualiza este archivo cuando cambie tu setup. El MCP de cada software vive en la máquina local, no aquí.

| Alias | Nombre | Máquina | Software | environment_id | Úsalo para |
|---|---|---|---|---|---|
| pc-fusion | (sin nombre aún) | PC escritorio (`Diseño`, Windows) | Fusion 360 | env_01Vjt7siQiyRUF42fLGjh7xm | Modelado paramétrico, ensambles, planos, variantes |
| mac-onshape | **Jaime** | MacBook-Pro-de-Miguel | Onshape | env_01U5Zt8hZfBweewuw4b5xCJS | CAD en la nube, Part Studios, planos y cotas, versiones |
| mac-blender | MacBook-Pro-de-Miguel | Blender | env_01CaBmHT823Qmqpk5AXFNznb | Mallas, renders, animación |
| mac-solidcraft | MacBook-Pro-de-Miguel | SolidCraft | env_01JmHLnACm4p4WZk2VS7Uops | (definir alcance) |
| mac-bambu | MacBook-Pro-de-Miguel | BambuLab | env_01XnsHLPgF1YP7HPcDLyZytm | Slicing e impresión 3D |

## Quién es quién (nombres)
- **Jarvis** = jefe de taller / supervisor. Único con ese nombre. Planea, delega, vigila y revisa; no modela.
- **Jaime** = diseñador especialista en Onshape (worker `mac-onshape`). Modela y acota; reporta a Jarvis.
- **Peter** (subagente supervisor de solo lectura en la sesión de Onshape) fue eliminado el 2026-11-19 por orden de Mike. Toda la supervisión la hace Jarvis.
- Los demás workers no tienen nombre propio todavía; se identifican por alias.

## Revisión periódica
- Tarea programada `trig_014zWUg2hg9Kb8GkTm8k7Mom`: lunes a viernes 17:44 hora de México (~18:00). La ejecuta Jarvis, en solo lectura, sobre la sesión de Jaime.
- Reemplaza a la antigua tarea de Peter (`supervisor-onshape-periodico`, ya borrada; su SKILL.md quedó en la Mac por si se recupera).

## Pendiente por confirmar
- [x] Que la sesión de Onshape en la MacBook adopte el nombre Jaime (hecho 2026-11-19, confirmado por Mike).
- [ ] Qué MCP exacto tiene cada worker y sus herramientas disponibles.
- [ ] Carpeta de intercambio entre MacBook y PC.
- [ ] Alcance de SolidCraft.
