# Progreso de GrantRadar

## Tarea 1. Crear el perfil de la organización

**Tarea y estado:** pendiente de aprobación del plan.

**Plan de trabajo:** crear una aplicación local de Streamlit en español para capturar la misión, ubicación, industria, población atendida y tipo de proyecto de una organización. Al validar el formulario, mostrar un resumen del perfil y conservarlo durante la sesión. Los cinco campos serían obligatorios y se tratarían como texto. Archivos propuestos: `PROJECT.md` para precisar el alcance de esta tarea y declarar la tecnología, `README.md` para documentar los comandos, `requirements.txt` para declarar Streamlit, `app.py` para la interfaz y `PROGRESS.md` para registrar los resultados. La tarea se considerará lista para revisión cuando la aplicación arranque con las instrucciones documentadas, acepte un perfil completo, explique qué campos faltan y sea usable en pantallas anchas y estrechas.

**Cambios realizados:** se revisaron los documentos y se inicializó este registro. La carpeta no contiene código de aplicación ni un repositorio Git. Git 2.55.0 está disponible y `.gitignore` ya excluye entornos virtuales, cachés de Python y archivos de configuración privada.

**Plan de pruebas:**

1. Instala las dependencias y arranca la aplicación con los comandos del `README.md`. Debe abrirse el formulario en español.
2. Envía el formulario vacío. Debe indicar qué campos completar y no debe mostrar un perfil nuevo.
3. Escribe solo espacios en uno de los campos y completa los demás. El formulario debe indicar que ese campo sigue vacío.
4. Rellena los cinco campos con datos ficticios y envía el formulario. El resumen debe mostrar los cinco valores ingresados, incluidos los acentos.
5. Cambia uno de los campos y vuelve a enviar el formulario. El resumen debe reflejar el perfil actualizado.
6. Revisa el formulario y el resumen en una ventana de escritorio y una vista móvil. Todos los campos y el botón deben poder usarse sin desplazamiento horizontal.

**Resultados de pruebas:** se inspeccionaron los archivos y se comprobó la instalación de Git. Las pruebas de aplicación están pendientes de implementación.

**Pendientes:** aprobar el plan. La inicialización de Git queda pendiente de autorización. Las fuentes de convocatorias, la compatibilidad, el calendario y las notificaciones quedan para tareas posteriores.
