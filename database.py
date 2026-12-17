# Guardamos el archivo junto a la aplicación aunque se abra desde otra carpeta.
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

RUTA = Path(__file__).with_name("grantradar.sqlite3")
# Los cinco campos obligatorios describen a la organización.
CAMPOS = ("Misión", "Ubicación", "Industria", "Población atendida", "Tipo de proyecto")
# Este campo es opcional y es el único que se usa para la afinidad.
AFINIDAD = "Palabras de afinidad (en inglés)"


# Solo se permite el número 1 para que nunca haya dos organizaciones.
# Si algo falla, SQLite deshace el cambio y cerramos el archivo.
@contextmanager
def conectar():
    with closing(sqlite3.connect(RUTA)) as conexion, conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS organizacion (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                mision TEXT NOT NULL, ubicacion TEXT NOT NULL,
                industria TEXT NOT NULL, poblacion TEXT NOT NULL, proyecto TEXT NOT NULL,
                palabras_afinidad TEXT NOT NULL DEFAULT ''
            )
        """)
        # Una base creada antes de este cambio tiene 5 columnas.
        # Le agregamos la nueva columna vacía sin tocar el perfil guardado.
        columnas = [fila[1] for fila in conexion.execute("PRAGMA table_info(organizacion)")]
        if "palabras_afinidad" not in columnas:
            conexion.execute(
                "ALTER TABLE organizacion ADD COLUMN palabras_afinidad TEXT NOT NULL DEFAULT ''"
            )
        yield conexion


# Devolvemos los datos con sus etiquetas o un perfil vacío al comenzar.
def leer_perfil():
    with conectar() as conexion:
        fila = conexion.execute(
            "SELECT mision, ubicacion, industria, poblacion, proyecto, palabras_afinidad "
            "FROM organizacion"
        ).fetchone()
    return dict(zip(CAMPOS + (AFINIDAD,), fila)) if fila else {}


# Los signos de pregunta separan el texto del usuario de las órdenes de SQLite.
# Si no llegan palabras de afinidad, se guarda un texto vacío.
def guardar_perfil(perfil):
    valores = tuple(perfil[campo] for campo in CAMPOS) + (perfil.get(AFINIDAD, ""),)
    with conectar() as conexion:
        conexion.execute(
            "INSERT OR REPLACE INTO organizacion "
            "(id, mision, ubicacion, industria, poblacion, proyecto, palabras_afinidad) "
            "VALUES (1, ?, ?, ?, ?, ?, ?)",
            valores,
        )


# La pantalla pide confirmación antes de llamar a esta función.
def eliminar_perfil():
    with conectar() as conexion:
        conexion.execute("DELETE FROM organizacion WHERE id = 1")
