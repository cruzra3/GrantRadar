# Progreso de GrantRadar

## Estado del proyecto: MVP

**Estado:** MVP registrado el 17 de diciembre de 2026, por decisión del usuario.

**Incluye:** tareas 1 a 4, completadas y con commit `1de5677`.

1. Perfil de la organización con los cinco campos obligatorios.
2. Búsqueda por palabra clave en Grants.gov, hasta 20 convocatorias.
3. Mi Organización con SQLite local, con edición y borrado confirmado.
4. Afinidad por palabras de afinidad en inglés, con numeración de fichas.

**No incluye:** tareas 5 a 7, que no están definidas. Tampoco incluye calendario de cierres, notificaciones, requisitos ni montos.

**Pendientes conocidos:**
- `AGENTS.md` sigue describiendo una plantilla vacía.
- La afinidad solo compara el título; el singular y el plural no coinciden.
- El navegador puede traducir la página y confundir los textos. El plan de pruebas pide apagar la traducción.

--------------------------------------------------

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

**Tarea y estado:** completada el 17 de diciembre de 2026, con aprobación del usuario. Las pruebas manuales en navegador pasaron según confirmó el usuario. Plan propuesto el 14 de diciembre de 2026 y aprobado el 15 de diciembre de 2026, con un ajuste: tras guardar el perfil, la pantalla se vuelve a dibujar para que la afinidad use los datos nuevos. El 16 de diciembre de 2026 el usuario pidió rediseñar la afinidad con un campo «Palabras de afinidad (en inglés)». El rediseño está más abajo y el usuario lo aprobó el 16 de diciembre de 2026, con la regla de excluir solo el término idéntico.

**Plan de trabajo original (14 de diciembre de 2026; lo sustituye el rediseño)**

El objetivo es ayudar a la organización a decidir qué convocatorias revisar primero. La búsqueda actual recupera hasta 20 fichas con título, agencia, cierre y enlace. Para esta primera versión se comparará el perfil con los títulos. La afinidad indica coincidencias de palabras y no confirma la elegibilidad.

1. En Buscar Subvenciones, ofrecer la opción «Ordenar por afinidad con mi perfil». Conservar el orden original al desactivarla. Sin perfil, permitir la búsqueda habitual e indicar dónde crear uno.
2. Comparar localmente los cinco campos guardados con cada título. Ignorar mayúsculas, acentos y palabras comunes. Usar palabras completas y un pequeño glosario español-inglés revisable, por ejemplo, salud y health. Mostrar las equivalencias usadas.
3. Contar una vez cada campo que tenga coincidencias. Mostrar, por ejemplo, «2 de 5 campos coinciden» y explicar qué palabras coinciden en cada campo. Ordenar de mayor a menor y conservar el orden original en empates. Mantener visibles las fichas sin coincidencias.
4. Recalcular al editar o borrar el perfil sin repetir la consulta. Enviar a Grants.gov únicamente la búsqueda habitual. No añadir servicios externos ni dependencias.

**Archivos previstos:** app.py para la opción y las explicaciones, compatibilidad.py para comparar y ordenar, PROJECT.md y README.md para documentar el alcance y el uso, y PROGRESS.md para registrar resultados.

**Criterios de éxito:** se conservan todas las fichas y sus enlaces, el orden se puede restaurar, cada coincidencia se puede comprobar y el perfil permanece en el equipo. La pantalla explica que un título puede omitir requisitos y dirige al usuario a la ficha oficial.

**Cambios realizados:**

- `compatibilidad.py` (nuevo): normaliza el texto, quita acentos, mayúsculas y palabras comunes, e ignora palabras de menos de 3 letras. Compara palabras completas, directas o traducidas con un glosario de unas 30 palabras en español. Cuenta cada campo una sola vez y ordena con `sorted`, que respeta el orden de Grants.gov en los empates.
- `app.py`: lee el perfil guardado al mostrar resultados. Sin perfil, explica dónde crearlo; si SQLite falla, avisa y muestra el orden original. Con perfil, ofrece la opción de afinidad, la advertencia de elegibilidad y el detalle por ficha. Las coincidencias se muestran con `st.text`, así el texto de Grants.gov no se interpreta como formato.
- Ajuste aprobado: al guardar el perfil, `app.py` vuelve a dibujar la pantalla con `st.rerun()`. El aviso «Perfil guardado en este equipo» se muestra después, igual que el de borrado.
- `PROJECT.md` y `README.md`: alcance, uso y limitaciones. No se añadieron dependencias ni servicios.

**Rediseño de la afinidad (propuesto y aprobado el 16 de diciembre de 2026)**

Objetivo: la organización escribe en inglés las palabras o frases que le interesan. La afinidad usa solo esas palabras. Los cinco campos actuales solo describen a la organización y no se usan para la afinidad.

Decisiones del usuario:

- Se añade un campo opcional, «Palabras de afinidad (en inglés)». Debajo lleva la nota «Palabras afines en inglés». Se acepta cualquier palabra, sin glosario.
- Las palabras o frases se separan con comas. Las comillas son opcionales: `'mental health', 'housing'` y `mental health, housing` funcionan igual.
- Cada palabra o frase se compara completa con el título.
- Solo deja de contar el término idéntico a la palabra clave buscada. Ejemplo: al buscar `health`, `'health'` no suma, porque casi todas las fichas la contienen y no ayuda a ordenar. `'mental health'` sí suma, porque es más específica. Para comparar se ignoran mayúsculas, acentos y comillas. El usuario cambió esta regla el 16 de diciembre de 2026; antes se excluía todo término que contuviera la palabra clave.
- Se quitan el glosario y la lista de palabras comunes. Junto a la palabra clave aparece «Escribe la palabra clave en inglés». No se bloquea ninguna búsqueda.
- El proyecto pasa de 5 a 7 tareas como máximo. Queda anotado al final de INSTRUCTIONS.md.

Funciones:

1. `database.py`: añadir la columna `palabras_afinidad` (texto, vacía si no hay palabras). Al abrir la base, si la tabla existente no tiene la columna, se agrega con `ALTER TABLE` y el perfil ya guardado se conserva. Sin este paso, SQLite rechazaría guardar 6 valores en una tabla de 5 columnas. Los cinco campos siguen siendo obligatorios.
2. Mi Organización: el campo nuevo va después de «Tipo de proyecto», con la nota «Palabras afines en inglés». La etiqueta incluye el ejemplo: «Palabras de afinidad (en inglés) · Ejemplo: 'mental health', 'housing'». Ajustado el 17 de diciembre de 2026; antes el ejemplo estaba dentro del campo. Al guardar, el campo se pasa en limpio: cada término entre comillas simples, separado por comas, sin repetidos ni vacíos. El resumen muestra los mismos términos o «Sin palabras de afinidad». La limpieza al guardar es la opción B, elegida el 17 de diciembre de 2026.
3. `compatibilidad.py`: separar el texto por comas y quitar espacios y comillas (' " ‘ ’ “ ”). Ignorar los términos vacíos y los repetidos, sin distinguir mayúsculas ni acentos. Un término coincide si todas sus palabras aparecen juntas y en el mismo orden en el título. Ejemplo: `'mental health'` coincide con «Mental Health Services», pero no con «Health and Mental Services». El guion cuenta como separador: `low-income` coincide con «Low Income». El singular y el plural siguen sin coincidir.
4. Buscar Subvenciones: la aplicación recuerda la palabra usada en la última búsqueda.
   - Sin perfil, o con el campo vacío, se ve «Para ordenar por afinidad, agrega palabras de afinidad en Mi Organización» y no aparece el interruptor.
   - Con términos, el interruptor funciona como ahora. Cada ficha muestra, por ejemplo, «Afinidad: 2 de 3 palabras coinciden» y debajo «'youth', 'research'».
   - El total no cuenta el término idéntico a la palabra buscada. Si existe, una nota dice cuál no cuenta y por qué.
   - Si el único término es idéntico a la palabra buscada, se explica que no hay con qué ordenar y se mantiene el orden original.
5. Se conservan la numeración «Subvención N de total», el orden estable en los empates, la advertencia de elegibilidad, el recálculo sin una consulta nueva y la recarga tras guardar. A Grants.gov solo se envía la palabra clave. No se añaden dependencias.

Archivos previstos: `database.py`, `compatibilidad.py`, `app.py`, `PROJECT.md` y `README.md` para describir el nuevo alcance, `INSTRUCTIONS.md` con el límite de 7 tareas y `PROGRESS.md`.

Criterios de éxito:

- El perfil guardado antes del cambio se abre con sus cinco datos y el campo nuevo vacío.
- Las palabras de afinidad se guardan, se editan, se recuperan al reiniciar y se borran con el perfil.
- Solo los términos escritos cuentan, completos y en orden, con o sin comillas.
- Solo el término idéntico a la palabra buscada deja de sumar, y la pantalla lo explica. Los términos que solo la contienen, como 'mental health', sí suman.
- Todas las fichas conservan su número y su enlace, y el orden original se puede restaurar.
- El perfil no sale del equipo.

**Pruebas automatizadas previstas (rediseño):** con fichas simuladas, una base temporal y AppTest:

- crear la columna en una base de 5 columnas sin perder el registro;
- leer términos con comillas simples, dobles y tipográficas, sin comillas, vacíos y repetidos;
- coincidencias de frases completas y en orden, y no coincidencias de frases desordenadas o de una palabra dentro de otra (`art` en «Department»);
- excluir solo el término idéntico a la palabra clave, sin importar mayúsculas, acentos ni comillas, y seguir contando 'mental health' al buscar health;
- caso en que el único término es idéntico a la búsqueda;
- empates estables y numeración;
- perfil sin palabras, edición y recálculo sin una consulta nueva, y borrado;
- comprobar que la consulta solo lleva la palabra clave.

**Plan de pruebas manuales (rediseño)**

Usa solo datos inventados. La prueba 9 borra el perfil: si el perfil guardado tiene datos reales, cópialos en una nota antes de empezar.

**Antes de empezar**

1. Abre la Terminal y entra a la carpeta GrantRadar.
2. Escribe `source .venv/bin/activate` y pulsa Enter.
3. Escribe `python -m streamlit run app.py --server.address 127.0.0.1` y pulsa Enter.
4. Abre en el navegador la dirección que aparece en la Terminal.
5. Apaga la traducción automática del navegador. En Chrome, pulsa el ícono de traducir en la barra de direcciones y elige «No traducir nunca este sitio». Si la página está traducida, la pantalla puede mostrar texto viejo o mal traducido.

**Resultado esperado:** ves el título GrantRadar, dos pestañas y textos en español. Los títulos de Grants.gov aparecerán en inglés.

x**Prueba 1. El perfil anterior sigue ahí**

1. Abre «Mi Organización».

**Resultado esperado:** si ya tenías un perfil guardado, ves sus cinco datos igual que antes. Hay un campo nuevo, «Palabras de afinidad (en inglés) · Ejemplo: 'mental health', 'housing'», vacío y con la nota «Palabras afines en inglés». El campo no tiene texto gris dentro. Si no tenías perfil, todo está vacío.

x**Prueba 2. Buscar sin palabras de afinidad**

1. Si no hay perfil, escribe estos datos y pulsa «Guardar perfil». Deja vacío el campo de palabras de afinidad.
   - Misión: `Apoyar a jóvenes con educación`
   - Ubicación: `Puerto Rico`
   - Industria: `Salud`
   - Población atendida: `Familias`
   - Tipo de proyecto: `Investigación`
2. Abre «Buscar Subvenciones». Junto a «Palabra clave» debe verse «Escribe la palabra clave en inglés».
3. Escribe `health` y pulsa «Buscar».
4. Escribe en un papel los títulos de las 3 primeras fichas, en orden.

**Resultado esperado:**

- El perfil se guarda aunque el campo nuevo esté vacío.
- Aparecen fichas numeradas: «Subvención 1 de 20», «Subvención 2 de 20»…
- Ves el aviso «Para ordenar por afinidad, agrega palabras de afinidad en Mi Organización».
- No aparece el interruptor.

x**Prueba 3. Guardar palabras de afinidad**

1. Abre «Mi Organización».
2. En «Palabras de afinidad (en inglés)», escribe exactamente: `'mental health', "youth", research, 'Youth', , housing, health`
3. Pulsa «Guardar cambios».

**Resultado esperado:**

- Aparece «Perfil guardado en este equipo».
- El campo de palabras de afinidad cambia a `'mental health', 'youth', 'research', 'housing', 'health'`.
- El resumen muestra los mismos cinco términos: mental health, youth, research, housing y health.
- «Youth» repetido y el espacio vacío entre comas ya no aparecen, ni en el campo ni en el resumen.
- Los cinco datos de antes no cambiaron.

x**Prueba 4. Ordenar por afinidad**

1. Vuelve a «Buscar Subvenciones». No pulses «Buscar».
2. Activa «Ordenar por afinidad con mi perfil».
3. Lee la nota que está arriba de las fichas y las primeras fichas.
4. Desactiva el interruptor y compara los 3 primeros títulos con tu papel.

**Resultado esperado:**

- La nota dice que 'health' no cuenta, porque es igual a la palabra buscada.
- Cada ficha dice «Afinidad: N de 4 palabras coinciden». Debajo aparecen los términos que coinciden, por ejemplo 'mental health' o 'research'.
- 'health' nunca aparece debajo de una ficha.
- Cada término que aparece debajo de una ficha también aparece en su título en inglés.
- Las fichas con más coincidencias salen primero, y las de 0 siguen visibles al final.
- La ficha de arriba dice «Subvención 1 de…».
- Al desactivar el interruptor, los 3 primeros títulos son iguales a los de tu papel.

x**Prueba 5. Las frases se comparan completas**

1. Escribe `mental` en «Palabra clave» y pulsa «Buscar». (Antes decía `services`. El 17 de diciembre de 2026 se cambió a `mental`, porque así es más probable que aparezcan títulos con «Mental».)
2. Activa el interruptor y busca fichas que digan «Mental» en el título.

**Resultado esperado:**

- 'mental health' sigue contando, porque no es igual a la palabra buscada (`mental`). No aparece ninguna nota de término excluido.
- Si el título dice «Mental Health» junto y en ese orden, la ficha muestra 'mental health'.
- Si el título tiene «Mental» y «Health» separados o en otro orden, no la muestra.
- Si ningún título dice «Mental Health», anótalo: esta prueba depende de lo que Grants.gov tenga publicado ese día.

x**Prueba 6. Cambiar las palabras sin volver a buscar**

1. Abre «Mi Organización».
2. Cambia las palabras de afinidad a `water, housing` y pulsa «Guardar cambios».
3. Vuelve a «Buscar Subvenciones». No pulses «Buscar».

**Resultado esperado:**

- El campo muestra `'water', 'housing'`.
- Las fichas son las mismas.
- Ahora dice «N de 2 palabras coinciden».
- Solo aparecen water o housing debajo de las fichas.

x**Prueba 7. La única palabra es igual a la búsqueda**

1. Cambia las palabras de afinidad a `'Health'` y guarda.
2. Busca `health` y activa el interruptor.

**Resultado esperado:** un aviso explica que tu única palabra de afinidad es igual a la palabra buscada y no hay con qué ordenar. Las fichas quedan en el orden original.

x**Prueba 8. Error en los campos obligatorios**

1. En «Mi Organización», borra el texto de Ubicación, escribe solo espacios y pulsa «Guardar cambios».

**Resultado esperado:** aparece «Completa estos campos: Ubicación.». El resumen anterior y las palabras de afinidad no cambian.

x**Prueba 9. Borrar el perfil**

1. Marca «Confirmo que quiero borrar el perfil de este equipo» y pulsa «Eliminar perfil».
2. Vuelve a «Buscar Subvenciones».

**Resultado esperado:**

- Aparece «Perfil eliminado» y los seis campos quedan vacíos.
- Las fichas siguen visibles y desaparece el interruptor.
- Vuelve el aviso de agregar palabras de afinidad.

**Prueba 10. Computadora y móvil**

1. Guarda otra vez un perfil de prueba con `youth, research`.
2. Busca `education` y activa el interruptor con la ventana grande.
3. Haz la ventana del ancho de un teléfono.

**Resultado esperado:**

- En los dos tamaños se leen el número, el título, la afinidad y los términos.
- Se puede pulsar «Abrir ficha oficial» sin mover la pantalla hacia los lados.
- Al terminar, borra el perfil de prueba y vuelve a escribir el perfil real si lo copiaste.

**Para terminar:** en la Terminal, pulsa Ctrl+C.

**Cambios realizados en el rediseño (16 de diciembre de 2026):**

- `database.py`: nueva constante `AFINIDAD` y columna `palabras_afinidad`, con texto vacío por defecto. Al conectar, `PRAGMA table_info` revisa las columnas. Si la tabla tiene la forma anterior, `ALTER TABLE` agrega la columna sin tocar el registro. `leer_perfil` devuelve 6 valores. `guardar_perfil` nombra cada columna y guarda un texto vacío si no recibe palabras de afinidad.
- `compatibilidad.py`: se reescribió. Se quitaron el glosario y las palabras comunes. Funciones nuevas:
  - `normalizar`: convierte el texto en palabras, sin mayúsculas ni acentos, y usa el guion como separador.
  - `leer_terminos`: separa por comas, quita las comillas ' " ‘ ’ “ ” y descarta los términos vacíos y repetidos.
  - `separar_terminos`: aparta solo el término idéntico a la palabra buscada.
  - `contiene` y `coincidencias`: buscan cada término con sus palabras juntas y en orden.
  - `ordenar`: ordena de forma estable.
- `app.py`:
  - Nota «Escribe la palabra clave en inglés» y la palabra buscada guardada en la sesión.
  - El interruptor solo aparece si hay palabras de afinidad. Se muestran una nota con el término excluido y un aviso cuando el único término es idéntico a la búsqueda.
  - Cada ficha muestra «Afinidad: N de M palabras coinciden» y los términos que coinciden.
  - El sexto campo es opcional, lleva la nota «Palabras afines en inglés» y un ejemplo de formato. El resumen muestra los términos leídos o «Sin palabras de afinidad».
  - La validación solo exige los cinco campos obligatorios.
- `PROJECT.md` y `README.md`: describen el nuevo alcance y su uso, y recomiendan apagar la traducción del navegador. `INSTRUCTIONS.md`: límite de 7 tareas, añadido antes de programar.

**Resultados de pruebas del rediseño (16 de diciembre de 2026):**

- Pasó `.venv/bin/python -m py_compile app.py compatibilidad.py database.py grants_gov.py`.
- Un script temporal con `.venv/bin/python`, fichas simuladas, bases SQLite temporales y AppTest ejecutó 42 comprobaciones, y todas pasaron en la primera ejecución:
  - migración de una base de 5 columnas, conservando un solo registro;
  - comillas mixtas y tipográficas, vacíos, repetidos y espacios;
  - frases juntas, desordenadas y separadas; palabra dentro de otra; guion; acentos; singular y plural;
  - exclusión solo del término idéntico, también con mayúsculas y con dos palabras;
  - empates estables, notas y avisos, orden y detalle, numeración y enlaces;
  - vuelta al orden original, recálculo sin una consulta nueva y aviso por término único idéntico;
  - error en un campo obligatorio y borrado de los seis campos;
  - comprobación de que la consulta solo lleva la palabra clave.
- Migración probada sobre una copia de `grantradar.sqlite3`: conservó Industria = Agua y agregó el campo vacío. `shasum -c` confirmó que el archivo original no cambió. La base real se migrará al abrir la aplicación.
- Consulta real a Grants.gov con `health` y los términos `'mental health', youth, research, health`: 'health' quedó excluido y 8 de 20 fichas coincidieron, todas con 'research'. Ese día ningún título contenía «mental health».
- No se probó en un navegador.

**Ajuste del 17 de diciembre de 2026: ejemplo en la etiqueta.** Durante la prueba 9, el usuario vio `'mental health', 'housing'` dentro del campo de afinidad después de borrar el perfil. Era el texto de muestra en gris, no un dato. La base estaba vacía. En Chrome sin ventana, con una copia del código y una base temporal, se repitieron tres secuencias: guardar y borrar; prueba 8 y luego prueba 9; y escribir sin guardar y borrar. En las tres, los seis campos quedaron vacíos. Por pedido del usuario, el ejemplo pasó a la etiqueta y se quitó el texto de muestra de `app.py`.

**Resultado.** Pasó `.venv/bin/python -m py_compile app.py`. Las 42 comprobaciones de AppTest pasaron, con la etiqueta nueva y sin texto de muestra. Las capturas de Chrome sin ventana a 1200 y 390 píxeles de ancho mostraron la etiqueta completa. En el ancho de teléfono, la etiqueta ocupa dos líneas y «mental health» queda partido entre ellas.

**Ajuste del 17 de diciembre de 2026: limpiar el campo al guardar (opción B).** El usuario esperaba que el campo dejara de mostrar el término repetido y el vacío. El plan decía que eso se vería en el resumen. Se eligió que el campo, el resumen y la afinidad muestren lo mismo.

**Cambio.**

- `compatibilidad.texto_limpio` convierte el campo en `'término', 'término'` usando `leer_terminos`.
- `app.py` guarda esa versión.
- El campo tiene una clave que cambia en cada guardado y cada borrado. Sin esa clave, si la versión limpia era igual a la ya guardada, Streamlit seguía mostrando lo que se escribió.
- Si falta un campo obligatorio, se conserva lo escrito para corregirlo y no se guarda nada.

**Resultados.**

- Pasó `.venv/bin/python -m py_compile app.py compatibilidad.py`.
- AppTest: 50 de 50 comprobaciones pasaron, las 42 anteriores y 8 nuevas. Las nuevas revisan la limpieza, el campo vacío, un apóstrofo dentro de un término (`children's health`), el guardado en limpio, la limpieza cuando el resultado no cambia, la conservación de lo escrito ante un error y el borrado.
- En Chrome sin ventana, con una copia del código, el campo mostró la versión limpia en los dos guardados y quedó vacío al borrar.
- El primer intento en Chrome falló con `AttributeError: module 'compatibilidad' has no attribute 'texto_limpio'`. Respondió un servidor de prueba viejo que no se había detenido y que tenía en memoria la versión anterior de `compatibilidad.py`. Se detuvo ese servidor y se repitió la prueba. Lección: después de cambiar el código, reinicia GrantRadar con Ctrl+C y vuelve a arrancarlo.

**Resultados de pruebas de la versión anterior (15 de diciembre de 2026):**

- Pasó `.venv/bin/python -m py_compile app.py compatibilidad.py database.py grants_gov.py`.
- Un script temporal con `.venv/bin/python`, fichas simuladas, una base SQLite temporal y AppTest ejecutó 24 comprobaciones. Revisó acentos, traducciones, palabras repetidas, palabras completas, palabras comunes, cero coincidencias, empates estables y búsqueda sin perfil. También revisó la opción visible justo después de guardar, el orden por afinidad, la advertencia, las fichas conservadas con su enlace, la vuelta al orden original, el recálculo sin una consulta nueva y el borrado. Además comprobó que la consulta solo recibió la palabra clave.
- La primera ejecución se detuvo por un error del script de prueba al unir dos listas de AppTest. En la segunda falló una comprobación: se esperaba que «Familias rurales» coincidiera con «Rural». La aplicación siguió el plan, porque las palabras completas no unen singular y plural. Se corrigió lo esperado y las 24 comprobaciones pasaron.
- Una consulta real a Grants.gov con `health` y un perfil ficticio ordenó 20 fichas. 19 tuvieron alguna coincidencia y las primeras mostraron 3 de 5 campos con «salud → health» e «investigacion → research».
- No se probó en un navegador. Las pruebas manuales quedan pendientes para el usuario.

**Pendientes:**

- Pruebas manuales del rediseño en el navegador: el usuario confirmó el 17 de diciembre de 2026 que pasaron bien. El usuario no detalló cada prueba; si quiere el registro prueba por prueba, debe indicarlo.
- Cierre de la Tarea 4 aprobado por el usuario el 17 de diciembre de 2026. Pendiente solo el commit en Git, que lo hace el usuario.
- Limitaciones que se mantienen: solo se compara el título, y el singular y el plural no coinciden. El glosario deja de usarse.
- Hallazgo del 16 de diciembre de 2026: con la traducción automática de Chrome activa, la pantalla mostraba títulos traducidos y texto viejo («Industria: salud → salud»), aunque la base de datos tenía Industria = Agua. No es un error del programa. El plan manual pide apagar la traducción.
- Las tareas 5 a 7 no están definidas. Se crearán sus secciones cuando el usuario indique su contenido.

**Ajuste propuesto el 16 de diciembre de 2026: número en cada ficha.** El usuario pidió numerar las fichas para saber cuántas hay. En app.py, cada ficha mostraría arriba del título «Subvención 3 de 20», según su posición en la pantalla. Con la afinidad activa, la numeración seguiría el orden nuevo, así que la ficha de arriba siempre sería la 1. Se verificaría con AppTest que los números van de 1 al total sin saltos, con la opción activa y sin ella. Archivos: app.py, README.md y PROGRESS.md. Aprobado el 16 de diciembre de 2026.

**Cambio y resultados.** En app.py, cada ficha muestra «Subvención N de total» arriba del título; el número sale de `enumerate`, que cuenta las fichas en el orden de la pantalla. En README.md se añadió una frase. Pasaron `.venv/bin/python -m py_compile app.py` y `git diff --check -- app.py README.md`. AppTest con fichas simuladas y una base temporal confirmó 1, 2 y 3 de 3 sin perfil, con la afinidad activa (la ficha que subió al primer lugar muestra el 1) y al desactivarla. Con 20 fichas, los números van del 1 al 20 sin saltos. Las 24 comprobaciones anteriores de la tarea 4 siguen pasando. No se probó en el navegador.

1. Busca `health` en Buscar Subvenciones.
2. Mira la primera ficha: arriba del título debe decir «Subvención 1 de 20» (o el total que muestre Grants.gov ese día).
3. Baja hasta la última ficha: debe decir, por ejemplo, «Subvención 20 de 20».
4. Si tienes un perfil guardado, activa «Ordenar por afinidad con mi perfil». La ficha de arriba debe decir otra vez «Subvención 1 de…».
