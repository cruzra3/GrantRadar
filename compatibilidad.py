# Comparamos el perfil con los títulos de las convocatorias sin usar internet.
import re
import unicodedata

# Palabras muy comunes que no ayudan a saber de qué trata una convocatoria.
PALABRAS_COMUNES = {
    # Español
    "con", "como", "del", "las", "los", "para", "por", "que", "sin", "sobre",
    "una", "uno", "unos", "unas", "entre", "desde", "hasta", "mas", "sus", "este",
    "esta", "estos", "estas", "otro", "otros", "todo", "todos", "nuestra", "nuestro",
    "proyecto", "proyectos", "programa", "programas", "organizacion",
    # Inglés
    "and", "for", "the", "with", "from", "into", "that", "this", "their", "our",
    "fiscal", "year", "program", "programs", "project", "projects", "grant", "grants",
    "funding", "opportunity", "notice",
}

# Glosario pequeño y revisable: palabra en español sin acentos -> palabras en inglés.
GLOSARIO = {
    "salud": ["health"],
    "educacion": ["education", "educational"],
    "escuela": ["school"],
    "escuelas": ["schools"],
    "ninos": ["children", "child"],
    "jovenes": ["youth"],
    "mujeres": ["women"],
    "familias": ["families"],
    "comunidad": ["community"],
    "comunidades": ["communities"],
    "vivienda": ["housing"],
    "agricultura": ["agriculture", "agricultural"],
    "alimentos": ["food"],
    "agua": ["water"],
    "energia": ["energy"],
    "ambiente": ["environment", "environmental"],
    "ambiental": ["environmental"],
    "investigacion": ["research"],
    "ciencia": ["science"],
    "ciencias": ["sciences"],
    "tecnologia": ["technology"],
    "arte": ["art", "arts"],
    "artes": ["arts"],
    "cultura": ["culture", "cultural"],
    "desarrollo": ["development"],
    "empleo": ["employment", "workforce"],
    "capacitacion": ["training"],
    "veteranos": ["veterans"],
    "discapacidad": ["disability", "disabilities"],
    "indigenas": ["tribal", "indigenous"],
    "seguridad": ["safety", "security"],
}


# Quitamos acentos y mayúsculas, y separamos el texto en palabras completas.
def palabras(texto):
    sin_acentos = unicodedata.normalize("NFKD", texto.lower())
    sin_acentos = "".join(letra for letra in sin_acentos if not unicodedata.combining(letra))
    return [
        palabra
        for palabra in re.findall(r"[a-z0-9]+", sin_acentos)
        if len(palabra) >= 3 and palabra not in PALABRAS_COMUNES
    ]


# Buscamos qué palabras de un campo aparecen en el título, solas o traducidas.
# Ejemplo: «Salud» en el perfil coincide con «Health» y se explica como «salud → health».
def coincidencias_de_campo(valor, palabras_titulo):
    encontradas = []
    for palabra in dict.fromkeys(palabras(valor)):
        if palabra in palabras_titulo:
            encontradas.append(palabra)
        for traduccion in GLOSARIO.get(palabra, []):
            if traduccion != palabra and traduccion in palabras_titulo:
                encontradas.append(f"{palabra} → {traduccion}")
    return encontradas


# Revisamos los campos uno por uno. Cada campo cuenta una sola vez aunque coincida varias veces.
def analizar(perfil, titulo):
    palabras_titulo = set(palabras(titulo))
    resultado = {}
    for campo, valor in perfil.items():
        encontradas = coincidencias_de_campo(valor, palabras_titulo)
        if encontradas:
            resultado[campo] = encontradas
    return resultado


# Ponemos primero las fichas con más campos en común.
# sorted es estable: en un empate se respeta el orden que dio Grants.gov.
def ordenar(fichas, perfil):
    analizadas = [(ficha, analizar(perfil, ficha["titulo"])) for ficha in fichas]
    return sorted(analizadas, key=lambda par: len(par[1]), reverse=True)
