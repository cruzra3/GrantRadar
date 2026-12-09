# Progreso de GrantRadar

## Tarea 1. Crear el perfil de la organización

**Tarea y estado:** completada. El usuario aprobó el cierre el 9 de diciembre de 2026. La implementación quedó registrada en el commit `71d6f1e`.

**Plan de trabajo:** crear una aplicación local de Streamlit en español para capturar la misión, ubicación, industria, población atendida y tipo de proyecto de una organización. Al validar el formulario, mostrar un resumen del perfil y conservarlo durante la sesión. Los cinco campos serían obligatorios y se tratarían como texto. Archivos propuestos: `PROJECT.md` para precisar el alcance de esta tarea y declarar la tecnología, `README.md` para documentar los comandos, `requirements.txt` para declarar Streamlit, `app.py` para la interfaz y `PROGRESS.md` para registrar los resultados. La tarea se considerará lista para revisión cuando la aplicación arranque con las instrucciones documentadas, acepte un perfil completo, explique qué campos faltan y sea usable en pantallas anchas y estrechas.

**Cambios realizados:** se inicializó el registro y se obtuvo aprobación para la tarea 1. Se añadió el formulario en `app.py`, se declaró Streamlit 1.68.0 en `requirements.txt` y se documentaron el alcance y los comandos en `PROJECT.md` y `README.md`. El último perfil válido se conserva en la sesión. En la revisión inicial no había repositorio Git. Al iniciar la implementación ya existía la rama `main` con un commit inicial.

**Plan de pruebas:**

1. Instala las dependencias y arranca la aplicación con los comandos del `README.md`. Debe abrirse el formulario en español.
2. Envía el formulario vacío. Debe indicar qué campos completar y no debe mostrar un perfil nuevo.
3. Escribe solo espacios en uno de los campos y completa los demás. El formulario debe indicar que ese campo sigue vacío.
4. Rellena los cinco campos con datos ficticios y envía el formulario. El resumen debe mostrar los cinco valores ingresados, incluidos los acentos.
5. Cambia uno de los campos y vuelve a enviar el formulario. El resumen debe reflejar el perfil actualizado.
6. Revisa el formulario y el resumen en una ventana de escritorio y una vista móvil. Todos los campos y el botón deben poder usarse sin desplazamiento horizontal.

**Resultados de pruebas:**

- `.venv/bin/python -m py_compile app.py` y `git diff --check` terminaron correctamente.
- Con Python 3.14.7 y Streamlit 1.68.0 preinstalados en otro entorno local, un script temporal de AppTest verificó los cinco campos, los errores por campos vacíos y espacios, los acentos, la actualización y la conservación del último perfil válido. La primera ejecución usó una ruta relativa que AppTest buscó en la carpeta temporal. Al usar la ruta absoluta de `app.py`, pasaron todas las comprobaciones.
- El servidor de Streamlit arrancó en `127.0.0.1:8519` con el entorno preinstalado y permiso para abrir el puerto local. El entorno restringido había impedido que el servidor abriera el puerto.
- La instalación en la nueva `.venv` falló inicialmente al resolver PyPI. La descarga autorizada se interrumpió tras comprobar el funcionamiento con Streamlit preinstalado en otro entorno. En la revisión posterior, la `.venv` de GrantRadar ya tenía Streamlit 1.68.0. `python -m pip check` confirmó que sus dependencias están en orden y las pruebas de AppTest volvieron a pasar en esa `.venv`.
- El usuario confirmó que la prueba manual en el navegador pasó el 9 de diciembre de 2026.

**Pendientes:** ninguno para esta tarea. Las fuentes de convocatorias, la compatibilidad, el calendario y las notificaciones quedan para tareas posteriores.
