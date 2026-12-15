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

--------------------------------------------------

## Tarea 2. Buscar convocatorias en Grants.gov

**Tarea y estado:** completada. El usuario aprobó el cierre el 15 de diciembre de 2026. Plan aprobado el 13 de diciembre de 2026. El usuario confirmó que PROJECT.md y PROGRESS.md guían el alcance. El código de esta tarea quedó guardado en el commit `adaf581`, junto con la tarea 3.

**Plan de trabajo:** añadir una búsqueda por palabra clave para ver hasta 20 convocatorias publicadas en Grants.gov. Cada resultado mostrará el título, la agencia, la fecha de cierre si está disponible y un enlace a la ficha oficial. La interfaz mostrará un aviso si no hay resultados o si el servicio no responde. Se propone usar [Search2, la API pública de Grants.gov](https://www.grants.gov/api/common/search2), con la biblioteca estándar de Python. Solo se enviará la palabra clave y los parámetros de búsqueda. El perfil quedará en la sesión. Archivos previstos: `app.py`, `grants_gov.py` (nuevo), `PROJECT.md`, `README.md` y `PROGRESS.md`. La tarea estará lista para revisión cuando una búsqueda real muestre datos que coincidan con la ficha oficial, los avisos sean claros y el formulario de perfil siga funcionando.

**Cambios realizados:** se revisaron los archivos y se registró este plan. La rama `main` estaba limpia al inicio y el cierre de la tarea 1 consta en el commit `522a7f6`. `AGENTS.md` aún describe una plantilla sin aplicación, aunque `app.py` y `requirements.txt` ya existen.

**Plan de pruebas:**

1. Abre GrantRadar con los pasos del `README.md`. Deja vacía la palabra clave y pulsa **Buscar**. Debe pedirte que escribas una palabra.
2. Escribe `education` y pulsa **Buscar**. Si hay resultados, abre una ficha y compara el título, la agencia y la fecha de cierre cuando esté disponible. Si no hay resultados, prueba una palabra que aparezca en una convocatoria publicada en Grants.gov.
3. Busca `zzzzgrantsradar0000`. Si Grants.gov devuelve cero resultados, la aplicación debe mostrar un aviso que lo explique.
4. Simula una falla de conexión durante la prueba. La aplicación debe mostrar un aviso en español y permitir otra búsqueda.
5. Guarda un perfil ficticio, haz una búsqueda y vuelve al resumen del perfil. Los cinco datos deben seguir visibles.

**Resultados de pruebas:** se revisó la documentación oficial de Search2. En la planificación quedaron pendientes la consulta y las pruebas.

**Implementación y verificación del 13 de diciembre de 2026**

- Se añadió la consulta en `grants_gov.py`, la búsqueda independiente en `app.py` y las instrucciones en `README.md` y `PROJECT.md`. La respuesta real usa `agency` y el ejemplo oficial usa `agencyName`. Se aceptan ambos.
- `.venv/bin/python -m py_compile app.py grants_gov.py` terminó sin errores. La primera consulta con curl falló por la restricción de red. Con acceso autorizado respondió Search2.
- Con `.venv/bin/python` y AppTest en scripts temporales, `education` mostró 20 fichas y `zzzzgrantsradar0000` mostró el aviso esperado. El lector web no mostró el detalle dinámico de Grants.gov. Se comprobó en [Simpler.Grants.gov](https://simpler.grants.gov/opportunity/057c2537-c4d5-4b51-b827-e764c81997d4) que coinciden título TCUP, agencia U.S. National Science Foundation y cierre del 11 de enero de 2027.
- La primera simulación falló al convertir un generador a JSON en el script de prueba. Tras usar una lista pasaron las comprobaciones de entrada vacía, cero resultados, tiempo de espera agotado, respuesta dañada, reintento, límite de 20, cierre ausente, parámetros sin perfil y conservación de los cinco valores.
- `git diff --check` señaló espacios finales preexistentes en AGENTS.md, fuera del alcance.

**Cierre del 15 de diciembre de 2026:** el usuario aprobó el cierre. La apertura del enlace en el navegador no quedó registrada como una prueba aparte.

**Pendientes:** ninguno para esta tarea. `AGENTS.md` aún describe una plantilla sin aplicación. Esto queda fuera del alcance de la tarea 2.

--------------------------------------------------

## Tarea 3. Mantenimiento de una organización

**Tarea y estado:** completada el 14 de diciembre de 2026. Autorizada el 13 de diciembre de 2026.

**Plan de trabajo:** separar búsqueda y mantenimiento con pestañas en app.py. Crear database.py para leer, actualizar y borrar un único perfil local con SQLite. Excluir los datos en .gitignore y documentar el uso en PROJECT.md y README.md. Se requiere recuperar los cinco campos al reiniciar, validar cambios, confirmar el borrado y conservar la búsqueda.

**Plan de pruebas:**

1. Abre Mi Organización. Completa los cinco campos con datos de prueba y guarda. Debe aparecer el resumen.
2. Reinicia la aplicación y abre Mi Organización. Debes ver los cinco valores.
3. Cambia la misión y guarda. Debe quedar un solo perfil actualizado.
4. Escribe solo espacios en Ubicación y guarda. Debe aparecer un error y conservarse el resumen anterior.
5. Busca education en Buscar Subvenciones. Vuelve a Mi Organización. El perfil debe seguir disponible.
6. Solo con un perfil de prueba, intenta eliminarlo sin confirmar. Debe conservarse. Confirma y elimina. Al volver a abrir la aplicación los campos deben estar vacíos.

**Cambios realizados:** app.py presenta dos pestañas sin menú lateral. database.py usa SQLite incluido en Python y limita la tabla a una fila. Se actualizó la documentación y se excluyeron la base y sus archivos auxiliares de Git. El perfil temporal anterior se ofrece para guardar si aún está disponible.

**Resultados de pruebas:** pasaron `.venv/bin/python -m py_compile app.py database.py` y `git check-ignore grantradar.sqlite3 grantradar.sqlite3-wal`. Con scripts temporales ejecutados mediante `.venv/bin/python -`, AppTest verificó las pestañas, alta, recuperación en otra sesión, edición sin duplicados, rechazo de espacios, búsqueda simulada, borrado con y sin confirmación y aviso ante un error de SQLite. Dos procesos independientes guardaron y recuperaron los cinco valores en una base temporal. No se usaron datos reales del perfil.

**Pruebas manuales:** el 14 de diciembre de 2026, el usuario confirmó que la Tarea 3 pasó las pruebas. La consulta real se probó en la tarea 2. Se conservó la preparación de Git de esa tarea por separado.

**Ajuste de la tarea 3.** En app.py, mostrar los cinco campos juntos en el orden del formulario. Verificar que Misión aparezca primero y Tipo de proyecto una sola vez al guardar, editar y reabrir.

**Cambio y resultados.** app.py usa un solo bloque de texto para el resumen. Pasaron `.venv/bin/python -m py_compile app.py` y AppTest con `.venv/bin/python -` sobre SQLite temporal. El texto coincidió con los cinco valores esperados al guardar, editar una misión de varias líneas y abrir sesiones nuevas. La captura posterior mostró que el navegador juntaba los campos.

1. Recarga Mi Organización y busca Resumen del perfil.
2. Comprueba que la misión aparece primero y que el tipo de proyecto aparece una sola vez al final.

**Ajuste visual.** La captura muestra que el navegador juntó los campos. En app.py usar una fila independiente por campo y verificar las cinco filas en orden.

**Resultado.** Cada campo tiene un bloque HTML independiente con etiqueta en negrita. Pasaron `.venv/bin/python -m py_compile app.py` y `git diff --check -- app.py PROGRESS.md`. Con `.venv/bin/python -`, AppTest generó cinco bloques en orden sin duplicados y conservó los caracteres especiales como texto en una base temporal. Playwright no está instalado en el entorno.

1. Recarga Mi Organización.
2. Verifica que cada etiqueta del resumen empiece en una línea nueva.

**Pestañas.** Ajustar en app.py y PROJECT.md el nombre de la primera pestaña a «Buscar Subvenciones» y verificar que el botón siga diciendo «Buscar».

**Resultado.** Se actualizó la etiqueta. AppTest con `.venv/bin/python -` confirmó ambas pestañas y el botón. Pasó `git diff --check -- app.py PROJECT.md PROGRESS.md`.

**Mayúscula en la segunda pestaña.** Actualizar app.py, README.md y PROJECT.md y comprobar ambas etiquetas.

**Resultado.** AppTest con `.venv/bin/python -` confirmó «Buscar Subvenciones» y «Mi Organización». Pasó `git diff --check -- app.py README.md PROJECT.md PROGRESS.md`.

--------------------------------------------------

## Tarea 4. Ordenar las subvenciones por afinidad con el perfil

**Tarea y estado:** pendiente de aprobación. Plan propuesto el 14 de diciembre de 2026.

**Plan de trabajo**

El objetivo es ayudar a la organización a decidir qué convocatorias revisar primero. La búsqueda actual recupera hasta 20 fichas con título, agencia, cierre y enlace. Para esta primera versión se comparará el perfil con los títulos. La afinidad indica coincidencias de palabras y no confirma la elegibilidad.

1. En Buscar Subvenciones, ofrecer la opción «Ordenar por afinidad con mi perfil». Conservar el orden original al desactivarla. Sin perfil, permitir la búsqueda habitual e indicar dónde crear uno.
2. Comparar localmente los cinco campos guardados con cada título. Ignorar mayúsculas, acentos y palabras comunes. Usar palabras completas y un pequeño glosario español-inglés revisable, por ejemplo, salud y health. Mostrar las equivalencias usadas.
3. Contar una vez cada campo que tenga coincidencias. Mostrar, por ejemplo, «2 de 5 campos coinciden» y explicar qué palabras coinciden en cada campo. Ordenar de mayor a menor y conservar el orden original en empates. Mantener visibles las fichas sin coincidencias.
4. Recalcular al editar o borrar el perfil sin repetir la consulta. Enviar a Grants.gov únicamente la búsqueda habitual. No añadir servicios externos ni dependencias.

**Archivos previstos:** app.py para la opción y las explicaciones, compatibilidad.py para comparar y ordenar, PROJECT.md y README.md para documentar el alcance y el uso, y PROGRESS.md para registrar resultados.

**Criterios de éxito:** se conservan todas las fichas y sus enlaces, el orden se puede restaurar, cada coincidencia se puede comprobar y el perfil permanece en el equipo. La pantalla explica que un título puede omitir requisitos y dirige al usuario a la ficha oficial.

**Cambios realizados:** solo se registró el plan.

**Plan de pruebas manuales**

1. En una instalación de prueba sin perfil, busca «health». Debes poder buscar sin crear una organización.
2. Guarda un perfil ficticio con «Salud» en Industria y «Puerto Rico» en Ubicación. Activa la opción. Si un título incluye «Health», debe aparecer la coincidencia con Industria.
3. Revisa las fichas. Las que tengan más campos en común deben aparecer primero. Desactiva la opción y comprueba que vuelve el orden inicial.
4. Cambia Industria en el perfil y vuelve a los resultados. Las explicaciones deben reflejar el cambio sin pulsar Buscar de nuevo.
5. Borra solo el perfil de prueba. Los resultados deben seguir disponibles en su orden original.

**Pruebas automatizadas previstas:** usar fichas simuladas para verificar traducciones, acentos, palabras repetidas, empates, cero coincidencias y búsqueda sin perfil. Comprobar que la consulta no contiene datos del perfil.

**Resultados de pruebas:** pendientes de implementación.

**Pendientes:** aprobar el alcance y el método de comparación antes de programar.
