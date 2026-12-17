# GrantRadar

GrantRadar es un proyecto para descubrir subvenciones según el perfil de una organización. El perfil de una organización se conserva en SQLite local.

## Cómo empezar

1. Consulta el alcance de la aplicación en [PROJECT.md](PROJECT.md).
2. Abre la carpeta del proyecto en Codex o adjunta los documentos en ChatGPT. Inicia la sesión con el **Prompt Maestro** de [INSTRUCTIONS.md](INSTRUCTIONS.md), donde también se explica el flujo de trabajo.
3. Consulta [PROGRESS.md](PROGRESS.md) para revisar el plan, los cambios y los resultados de las pruebas.

## Ejecutar GrantRadar en macOS

Desde la carpeta `GrantRadar`, con Python 3.14 instalado:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py --server.address 127.0.0.1
```

Abre la dirección que muestra la terminal. Para verificar el formulario, sigue el plan de pruebas de [PROGRESS.md](PROGRESS.md). Para detener el servidor, presiona Ctrl+C.

## Buscar convocatorias

Con la aplicación abierta, escribe una palabra como `education` y pulsa **Buscar**. Puedes buscar sin llenar el perfil. Necesitas internet para consultar Grants.gov. Solo se envían la palabra clave, el límite de 20 y el filtro de convocatorias publicadas. Evita escribir datos privados.

Cada ficha muestra su número y el total, por ejemplo «Subvención 3 de 20», para saber cuántas hay. Abre la ficha oficial para verificar los requisitos y el cierre. Las fechas numéricas de Grants.gov usan mes/día/año. Para probar la búsqueda, sigue la tarea 2 de [PROGRESS.md](PROGRESS.md).

## Mi Organización

Abre la pestaña **Mi Organización**, completa los cinco campos y pulsa **Guardar perfil**. Para editar, vuelve a esa pestaña y pulsa **Guardar cambios** después de modificar los datos. Revisa el resumen para confirmar lo guardado. Para borrar el perfil, marca la confirmación y pulsa **Eliminar perfil**.

SQLite viene con Python. El archivo `grantradar.sqlite3` se crea junto a la aplicación y queda excluido de Git. Todas las sesiones de esta instalación comparten el mismo perfil. Quien tenga acceso al archivo puede leerlo. Si el perfil anterior sigue en la sesión, revisa los valores y guárdalos para conservarlos.

Para comprobar la sintaxis ejecuta `python -m py_compile app.py database.py` en el entorno activo. Sigue las pruebas de la tarea 3 en [PROGRESS.md](PROGRESS.md) con datos ficticios.

## Ordenar por afinidad

En **Mi Organización**, escribe en **Palabras de afinidad (en inglés)** las palabras o frases que te interesan, separadas por comas. Las comillas son opcionales: `'mental health', 'housing'` y `mental health, housing` funcionan igual. Este campo es opcional y es el único que se usa para la afinidad. Al guardar, el campo se pasa en limpio: `'mental health', 'housing'`, sin repetidos ni espacios vacíos.

Después de una búsqueda, activa **Ordenar por afinidad con mi perfil**. Cada ficha muestra, por ejemplo, `Afinidad: 2 de 4 palabras coinciden` y cuáles coinciden. Una frase coincide solo si sus palabras aparecen juntas y en el mismo orden en el título. El término igual a la palabra buscada no cuenta, porque casi todas las fichas lo tienen: al buscar `health`, `'health'` no suma, pero `'mental health'` sí. Desactiva la opción para volver al orden de Grants.gov.

La comparación ocurre en este equipo y solo usa el título. El singular y el plural no coinciden. Una coincidencia no significa que la organización cumpla los requisitos: abre siempre la ficha oficial. Si el navegador traduce la página, apaga la traducción para ver los títulos y las coincidencias reales.

Para comprobar la sintaxis ejecuta `python -m py_compile app.py compatibilidad.py database.py grants_gov.py`. Sigue las pruebas de la tarea 4 en [PROGRESS.md](PROGRESS.md) con datos ficticios.
