# GrantRadar

GrantRadar es un proyecto para descubrir subvenciones según el perfil de una organización. La primera tarea permite crear y revisar ese perfil en una sesión local.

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
