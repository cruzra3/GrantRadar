# Separamos la pantalla, el almacenamiento local y la consulta por internet.
import sqlite3
from html import escape

import streamlit as st

import database
from grants_gov import buscar_convocatorias

# Las pestañas permiten cambiar de vista sin salir de la aplicación.
st.set_page_config(page_title="GrantRadar")
st.title("GrantRadar")
busquedas, organizacion = st.tabs(["Buscar Subvenciones", "Mi Organización"])

with busquedas:
    # La búsqueda tiene su propio botón para poder usarla sin guardar un perfil.
    st.header("Convocatorias de Grants.gov")
    st.caption("Se envía la palabra clave a Grants.gov. Tu perfil se queda en este equipo.")
    with st.form("busqueda"):
        palabra = st.text_input("Palabra clave", placeholder="Ejemplo: education").strip()
        buscar = st.form_submit_button("Buscar")

    # Solo consultamos al pulsar Buscar y quitamos los resultados anteriores.
    if buscar:
        st.session_state.pop("resultados", None)
        if not palabra:
            st.warning("Escribe una palabra clave para buscar.")
        else:
            with st.spinner("Buscando en Grants.gov…"):
                st.session_state["resultados"] = buscar_convocatorias(palabra)

    # Conservamos las fichas al editar el perfil y explicamos si falta información.
    if "resultados" in st.session_state:
        resultados = st.session_state["resultados"]
        if resultados is None:
            st.error("No se pudo consultar Grants.gov. Inténtalo de nuevo.")
        elif not resultados:
            st.info("No se encontraron convocatorias publicadas. Prueba otra palabra.")
        else:
            st.caption("Se muestran hasta 20 convocatorias. Fechas en mes/día/año.")
            for ficha in resultados:
                with st.container(border=True):
                    st.text(ficha["titulo"], width="stretch")
                    st.text(f"Agencia: {ficha['agencia']}\nCierre: {ficha['cierre']}", width="stretch")
                    st.link_button("Abrir ficha oficial", ficha["enlace"])


# Recuperamos los datos guardados y rescatamos el perfil temporal si aún existe.
def mostrar_organizacion():
    guardado = database.leer_perfil()
    inicial = guardado or st.session_state.get("perfil_guardado", {})
    st.header("Perfil de la organización")
    st.caption("Los cinco campos son obligatorios. El perfil se guarda en este equipo.")

    # Mostramos los valores actuales para poder corregirlos en el mismo formulario.
    with st.form("perfil_organizacion"):
        perfil = {}
        for campo in database.CAMPOS:
            entrada = st.text_area if campo == "Misión" else st.text_input
            perfil[campo] = entrada(campo, value=inicial.get(campo, "")).strip()
        guardar = st.form_submit_button(
            "Guardar cambios" if guardado else "Guardar perfil", type="primary"
        )

    # Un campo en blanco deja intactos los últimos datos válidos.
    if guardar:
        faltan = [campo for campo, valor in perfil.items() if not valor]
        if faltan:
            st.error("Completa estos campos: " + ", ".join(faltan) + ".")
        else:
            database.guardar_perfil(perfil)
            st.session_state.pop("perfil_guardado", None)
            guardado = perfil
            st.success("Perfil guardado en este equipo.")

    # El resumen muestra solo lo que ya se guardó en el archivo.
    if guardado:
        st.subheader("Resumen del perfil")
        # Cada campo ocupa su propia fila y su valor se muestra como texto.
        filas = [
            f"<div><strong>{campo}:</strong> {escape(guardado[campo])}</div>"
            for campo in database.CAMPOS
        ]
        st.html("".join(filas))

        # Pedimos confirmación y volvemos a dibujar los campos tras el borrado.
        with st.form("borrado", clear_on_submit=True):
            confirmar = st.checkbox("Confirmo que quiero borrar el perfil de este equipo")
            eliminar = st.form_submit_button("Eliminar perfil")
        if eliminar and confirmar:
            database.eliminar_perfil()
            st.session_state.pop("perfil_guardado", None)
            st.session_state["borrado_completo"] = True
            st.rerun()
        elif eliminar:
            st.warning("Marca la casilla para confirmar la eliminación.")


# Si el archivo no está disponible, la búsqueda sigue funcionando.
with organizacion:
    if st.session_state.pop("borrado_completo", False):
        st.success("Perfil eliminado.")
    try:
        mostrar_organizacion()
    except sqlite3.Error:
        st.error("No se pudo acceder al perfil local. Revisa los permisos de la carpeta y vuelve a intentarlo.")
