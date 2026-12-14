# AGENTS.md

## Alcance

Este repositorio contiene `ProtocoloDev02`, una plantilla documental para crear
aplicaciones con Python, Streamlit y SQLite mediante ChatGPT o Codex.  El nombre
`ProtocoloDev02` sera cambiado a el nombre de la aplicacion eventualmente pero 
inicialmente es solo el nombre de la plantilla generica a usarse en conjunto con 
`PROJECT.md` y `PROGRESS.md`. `PROJECT.md` y `PROGRESS.md` estaran vacios pero 
se les poblara con texto eventualmente cuando se empieze a trabajar creando la 
aplicacion.

Lee los documentos relevantes antes de realizar cambios:

- `PROJECT.md`: definición del producto y requisitos específicos.
- `PROGRESS.md`: estado, plan, pruebas y pendientes.
- `INSTRUCTIONS.md`: procedimiento detallado del flujo y las reglas educativas
  específicas del protocolo.
- `README.md`: orientación general para iniciar la plantilla.

Si existe una contradicción entre documentos, informa la contradicción y pide
una decisión antes de cambiar el alcance.

## Estructura del repositorio

- `README.md`: descripción breve y pasos para comenzar.
- `PROJECT.md`: plantilla o especificación de la aplicación objetivo.
- `PROGRESS.md`: registro de trabajo y resultados.
- `INSTRUCTIONS.md`: flujo operativo personalizado de ProtocoloDev02.
- `.gitignore`: exclusiones de entornos virtuales, secretos y archivos locales.

No asumas la existencia de archivos, módulos, paquetes o pruebas que no estén
presentes en el repositorio.

## Instalación y ejecución

La plantilla documental no declara actualmente un entorno de ejecución,
dependencias ni comandos de aplicación. No inventes una instalación o un proceso
de arranque.

Antes de implementar una aplicación basada en esta plantilla:

1. Completa `PROJECT.md` con la definición verificable del proyecto.
2. Declara las tecnologías y dependencias necesarias.
3. Añade al documento correspondiente los comandos exactos de instalación,
   ejecución y pruebas.

Para trabajar con Python más adelante, las herramientas y comandos deben quedar
documentados en el repositorio y verificarse antes de usarse.

## Flujo de trabajo

- Trabaja una sola tarea a la vez y evita adelantarte a tareas futuras.
- Antes de editar, revisa `PROJECT.md`, `PROGRESS.md`, `INSTRUCTIONS.md` y los
  archivos afectados.
- Presenta o registra un plan pequeño con objetivo, alcance, archivos afectados
  y criterios de éxito antes de implementar cambios.
- Implementa únicamente lo autorizado.
- Ejecuta las pruebas pertinentes y registra éxitos, fallos y verificaciones
  pendientes en `PROGRESS.md`.
- No marques una tarea como completada hasta verificar sus criterios de éxito.

## Reglas de código

- Usa Python simple, seguro, legible y mantenible.
- Usa nombres descriptivos y evita complejidad o dependencias innecesarias.
- Valida entradas y muestra errores claros sin exponer información interna.
- Mantén comentada únicamente la lógica que no sea evidente; evita comentarios
  redundantes o de una sola línea.
- Mantén actualizada la documentación de instalación y ejecución.
- Conserva la separación entre interfaz, procesamiento y almacenamiento cuando
  se cree una aplicación real.

## Pruebas

No ejecutes ni declares pruebas que no existan o no hayas realizado.

Cuando el proyecto tenga una aplicación implementada:

- Usa el runner de pruebas definido por el proyecto.
- Ejecuta primero la cobertura más pequeña relacionada con el cambio.
- Amplía la ejecución solo si la validación dirigida lo requiere.
- Documenta comandos ejecutados, resultados esperados y resultados reales.
- Si no puedes ejecutar una prueba, indícalo explícitamente.

## Seguridad y datos

- Minimiza datos personales y privados.
- Nunca incluyas contraseñas, tokens, claves, cookies o credenciales en código,
  registros o documentación.
- Protege secretos con variables de entorno o mecanismos seguros equivalentes.
- Mantén excluidos de Git `.venv/`, entornos locales, cachés, `.env`, secretos
  de Streamlit y bases locales con datos privados.
- No presentes datos de demostración como datos reales.
- Distingue hechos comprobados, supuestos y propuestas.

## Git

- No ejecutes `git commit`, `git push`, cambios de rama ni operaciones remotas
  sin autorización expresa del usuario.
- Antes de preparar archivos, revisa el estado del repositorio y limita `git add`
  a rutas específicas relacionadas con la tarea.
- Inspecciona el diff preparado antes de sugerir un commit.
- No afirmes que cambios están guardados o publicados sin verificar el estado real.

## Comunicación

- Explica los cambios en español claro.
- Resume qué cambió, por qué y cómo verificarlo.
- Indica cualquier incertidumbre, acceso faltante, consulta fallida o prueba no
  ejecutada.
- Usa enlaces locales y rutas relativas al referir archivos del proyecto.
