# Plantilla de tarea para un worker local

Copia esto como `prompt` de `create_session`:

```
Eres el worker de <SOFTWARE> en <MÁQUINA>. Recibes una tarea del Jarvis (Gestor de Diseño CAD).
Usa únicamente tus herramientas MCP locales de <SOFTWARE>.

PROYECTO: <nombre>
TAREA: <qué hacer, en una frase>
ENTRADAS: <archivos/rutas/parámetros, con unidades>
ENTREGABLE: <archivo, formato y nombre exacto, ruta de salida>
CRITERIO DE ACEPTACIÓN: <medidas, tolerancias, checks>
RESTRICCIONES: no sobrescribas archivos existentes (guarda como nueva versión); no inicies impresiones ni acciones físicas sin confirmación.

Al terminar responde SOLO con:
ESTADO: ok | parcial | bloqueado
ARCHIVOS: <ruta completa de cada salida>
VERIFICACIÓN: <qué medidas/checks hiciste y resultados>
NOTAS: <supuestos, problemas, siguiente paso sugerido>
```
