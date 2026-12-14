# Guardamos el archivo junto a la aplicación aunque se abra desde otra carpeta.
import sqlite3
from contextlib import closing, contextmanager
from pathlib import Path

RUTA = Path(__file__).with_name("grantradar.sqlite3")
CAMPOS = ("Misión", "Ubicación", "Industria", "Población atendida", "Tipo de proyecto")


# Solo se permite el número 1 para que nunca haya dos organizaciones.
# Si algo falla, SQLite deshace el cambio y cerramos el archivo.
@contextmanager
def conectar():
    with closing(sqlite3.connect(RUTA)) as conexion, conexion:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS organizacion (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                mision TEXT NOT NULL, ubicacion TEXT NOT NULL,
                industria TEXT NOT NULL, poblacion TEXT NOT NULL, proyecto TEXT NOT NULL
            )
        """)
        yield conexion


# Devolvemos los datos con sus etiquetas o un perfil vacío al comenzar.
def leer_perfil():
    with conectar() as conexion:
        fila = conexion.execute(
            "SELECT mision, ubicacion, industria, poblacion, proyecto FROM organizacion"
        ).fetchone()
    return dict(zip(CAMPOS, fila)) if fila else {}


# Los signos de pregunta separan el texto del usuario de las órdenes de SQLite.
def guardar_perfil(perfil):
    with conectar() as conexion:
        conexion.execute(
            "INSERT OR REPLACE INTO organizacion VALUES (1, ?, ?, ?, ?, ?)",
            tuple(perfil[campo] for campo in CAMPOS),
        )


# La pantalla pide confirmación antes de llamar a esta función.
def eliminar_perfil():
    with conectar() as conexion:
        conexion.execute("DELETE FROM organizacion WHERE id = 1")
