# Estas herramientas de Python permiten enviar y leer datos por internet.
import json
from http.client import HTTPException
from urllib.request import Request, urlopen


# Pedimos solo convocatorias publicadas y dejamos el perfil en la aplicación.
def buscar_convocatorias(palabra):
    parametros = {"keyword": palabra, "rows": 20, "oppStatuses": "posted"}
    solicitud = Request(
        "https://api.grants.gov/v1/api/search2",
        data=json.dumps(parametros).encode(),
        headers={"Content-Type": "application/json"},
    )

    # Limitamos la espera y distinguimos una respuesta dañada de una lista vacía.
    try:
        with urlopen(solicitud, timeout=12) as respuesta:
            contenido = json.load(respuesta)
        if contenido["errorcode"] != 0:
            return None
        resultados = contenido["data"]["oppHits"]
        if not isinstance(resultados, list):
            return None

        # Revisamos los datos antes de formar enlaces con números de ficha.
        fichas = []
        for dato in resultados[:20]:
            numero = str(dato["id"])
            if not numero.isascii() or not numero.isdigit():
                return None
            fichas.append({
                "titulo": dato["title"].strip() or "Sin título",
                "agencia": (dato.get("agency") or dato.get("agencyName") or dato.get("agencyCode") or "No indicada").strip(),
                "cierre": (dato.get("closeDate") or "").strip() or "No indicado",
                "enlace": f"https://www.grants.gov/search-results-detail/{numero}",
            })
        return fichas
    except (OSError, HTTPException, ValueError, KeyError, TypeError, AttributeError):
        # La pantalla mostrará un aviso sin revelar detalles internos.
        return None
