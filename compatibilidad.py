# Comparamos las palabras de afinidad del perfil con los títulos, sin usar internet.
import re
import unicodedata

# Comillas que la persona puede escribir alrededor de un término; todas son opcionales.
COMILLAS = "'\"‘’“”"


# Convertimos un texto en una lista de palabras sin mayúsculas ni acentos.
# Ejemplo: «Mental-Health» se vuelve ("mental", "health"). El guion separa palabras.
def normalizar(texto):
    sin_acentos = unicodedata.normalize("NFKD", texto.lower())
    sin_acentos = "".join(letra for letra in sin_acentos if not unicodedata.combining(letra))
    return tuple(re.findall(r"[a-z0-9]+", sin_acentos))


# Leemos el campo del perfil: separamos por comas y quitamos espacios y comillas.
# Ejemplo: "'mental health', youth, 'Youth', ," da ["mental health", "youth"].
def leer_terminos(texto):
    terminos = []
    vistos = set()
    for parte in texto.split(","):
        termino = " ".join(parte.strip().strip(COMILLAS).split())
        clave = normalizar(termino)
        # Saltamos los vacíos y los repetidos, aunque cambien mayúsculas o comillas.
        if clave and clave not in vistos:
            vistos.add(clave)
            terminos.append(termino)
    return terminos


# Pasamos el campo en limpio para guardarlo igual a como se usará.
# Ejemplo: "youth, 'Youth', , research" se guarda como "'youth', 'research'".
def texto_limpio(texto):
    return ", ".join(f"'{termino}'" for termino in leer_terminos(texto))


# Separamos el término igual a la palabra buscada, porque casi todas las fichas lo tienen.
# Al buscar «health», 'health' no cuenta, pero 'mental health' sí.
def separar_terminos(terminos, palabra_clave):
    clave = normalizar(palabra_clave)
    cuentan = [termino for termino in terminos if normalizar(termino) != clave]
    excluidos = [termino for termino in terminos if normalizar(termino) == clave]
    return cuentan, excluidos


# Un término coincide si todas sus palabras están juntas y en el mismo orden en el título.
# 'mental health' coincide con «Mental Health Services», pero no con «Health and Mental».
def contiene(palabras_titulo, palabras_termino):
    largo = len(palabras_termino)
    return any(
        palabras_titulo[inicio:inicio + largo] == palabras_termino
        for inicio in range(len(palabras_titulo) - largo + 1)
    )


# Devolvemos los términos que aparecen en un título, en el orden en que se escribieron.
def coincidencias(terminos, titulo):
    palabras_titulo = normalizar(titulo)
    return [termino for termino in terminos if contiene(palabras_titulo, normalizar(termino))]


# Ponemos primero las fichas con más términos en común.
# sorted es estable: en un empate se respeta el orden que dio Grants.gov.
def ordenar(fichas, terminos):
    analizadas = [(ficha, coincidencias(terminos, ficha["titulo"])) for ficha in fichas]
    return sorted(analizadas, key=lambda par: len(par[1]), reverse=True)
