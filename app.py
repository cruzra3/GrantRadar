# Separamos la pantalla, el almacenamiento local y la consulta por internet.
import sqlite3
from html import escape

import streamlit as st

import compatibilidad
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
        st.caption("Escribe la palabra clave en inglés.")
        buscar = st.form_submit_button("Buscar")

    # Solo consultamos al pulsar Buscar y quitamos los resultados anteriores.
    # Recordamos la palabra para no contarla en la afinidad.
    if buscar:
        st.session_state.pop("resultados", None)
        if not palabra:
            st.warning("Escribe una palabra clave para buscar.")
        else:
            st.session_state["palabra_buscada"] = palabra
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

            # Leemos el perfil guardado en este equipo. Si falla, la búsqueda sigue igual.
            try:
                perfil = database.leer_perfil()
            except sqlite3.Error:
                perfil = {}
                st.warning("No se pudo leer el perfil local. Se muestra el orden original.")

            # Solo las palabras de afinidad sirven para ordenar; los cinco campos no se usan.
            terminos = compatibilidad.leer_terminos(perfil.get(database.AFINIDAD, ""))
            ordenar = False
            if terminos:
                ordenar = st.toggle("Ordenar por afinidad con mi perfil", key="ordenar_afinidad")
            else:
                st.info("Para ordenar por afinidad, agrega palabras de afinidad en Mi Organización.")

            # Si una palabra es igual a la búsqueda, casi todas las fichas la tienen: no cuenta.
            fichas = [(ficha, None) for ficha in resultados]
            if ordenar:
                cuentan, excluidos = compatibilidad.separar_terminos(
                    terminos, st.session_state.get("palabra_buscada", "")
                )
                if excluidos:
                    st.caption(
                        f"'{excluidos[0]}' no cuenta para la afinidad porque es igual a la palabra buscada."
                    )
                if not cuentan:
                    st.info(
                        "Tu única palabra de afinidad es igual a la palabra buscada, "
                        "así que no hay con qué ordenar. Se muestra el orden original."
                    )
                else:
                    # La afinidad solo mira el título; no decide si la organización califica.
                    st.caption(
                        "La afinidad busca tus palabras de afinidad en el título de cada convocatoria. "
                        "No confirma la elegibilidad: un título puede omitir requisitos. "
                        "Revisa siempre la ficha oficial."
                    )
                    fichas = compatibilidad.ordenar(resultados, cuentan)

            # Dibujamos cada ficha; con la opción activa añadimos qué palabras coinciden.
            # El número sigue el orden de la pantalla: «Subvención 1 de 20» es la de arriba.
            for numero, (ficha, coincidencias) in enumerate(fichas, start=1):
                with st.container(border=True):
                    st.caption(f"Subvención {numero} de {len(fichas)}")
                    st.text(ficha["titulo"], width="stretch")
                    st.text(f"Agencia: {ficha['agencia']}\nCierre: {ficha['cierre']}", width="stretch")
                    if coincidencias is not None:
                        detalle = f"Afinidad: {len(coincidencias)} de {len(cuentan)} palabras coinciden"
                        if coincidencias:
                            detalle += "\n" + ", ".join(f"'{termino}'" for termino in coincidencias)
                        st.text(detalle, width="stretch")
                    st.link_button("Abrir ficha oficial", ficha["enlace"])


# Recuperamos los datos guardados y rescatamos el perfil temporal si aún existe.
def mostrar_organizacion():
    guardado = database.leer_perfil()
    inicial = guardado or st.session_state.get("perfil_guardado", {})
    st.header("Perfil de la organización")
    st.caption(
        "Los cinco primeros campos son obligatorios y describen a la organización. "
        "El perfil se guarda en este equipo."
    )

    # Mostramos los valores actuales para poder corregirlos en el mismo formulario.
    with st.form("perfil_organizacion"):
        perfil = {}
        for campo in database.CAMPOS:
            entrada = st.text_area if campo == "Misión" else st.text_input
            perfil[campo] = entrada(campo, value=inicial.get(campo, "")).strip()

        # Campo opcional: solo estas palabras se usan para ordenar por afinidad.
        # El ejemplo va en la etiqueta, no dentro del campo, para que no parezca un dato guardado.
        # La clave cambia en cada guardado o borrado para que el campo muestre la versión en limpio,
        # aunque esta sea igual a la que ya estaba guardada.
        perfil[database.AFINIDAD] = compatibilidad.texto_limpio(st.text_area(
            f"{database.AFINIDAD} · Ejemplo: 'mental health', 'housing'",
            value=inicial.get(database.AFINIDAD, ""),
            key=f"afinidad_{st.session_state.get('version_afinidad', 0)}",
        ))
        st.caption(
            "Palabras afines en inglés. Sepáralas con comas; las comillas son opcionales."
        )
        guardar = st.form_submit_button(
            "Guardar cambios" if guardado else "Guardar perfil", type="primary"
        )

    # Un campo obligatorio en blanco deja intactos los últimos datos válidos.
    if guardar:
        faltan = [campo for campo in database.CAMPOS if not perfil[campo]]
        if faltan:
            st.error("Completa estos campos: " + ", ".join(faltan) + ".")
        else:
            # Volvemos a dibujar la pantalla para que la búsqueda use el perfil nuevo.
            database.guardar_perfil(perfil)
            st.session_state.pop("perfil_guardado", None)
            st.session_state["guardado_completo"] = True
            st.session_state["version_afinidad"] = st.session_state.get("version_afinidad", 0) + 1
            st.rerun()

    # El resumen muestra solo lo que ya se guardó en el archivo.
    if guardado:
        st.subheader("Resumen del perfil")
        # Cada campo ocupa su propia fila y su valor se muestra como texto.
        filas = [
            f"<div><strong>{campo}:</strong> {escape(guardado[campo])}</div>"
            for campo in database.CAMPOS
        ]
        # Mostramos los términos tal como se leerán al ordenar, sin repetidos ni vacíos.
        terminos = compatibilidad.leer_terminos(guardado[database.AFINIDAD])
        texto_afinidad = ", ".join(terminos) if terminos else "Sin palabras de afinidad"
        filas.append(
            f"<div><strong>{database.AFINIDAD}:</strong> {escape(texto_afinidad)}</div>"
        )
        st.html("".join(filas))

        # Pedimos confirmación y volvemos a dibujar los campos tras el borrado.
        with st.form("borrado", clear_on_submit=True):
            confirmar = st.checkbox("Confirmo que quiero borrar el perfil de este equipo")
            eliminar = st.form_submit_button("Eliminar perfil")
        if eliminar and confirmar:
            database.eliminar_perfil()
            st.session_state.pop("perfil_guardado", None)
            st.session_state["borrado_completo"] = True
            st.session_state["version_afinidad"] = st.session_state.get("version_afinidad", 0) + 1
            st.rerun()
        elif eliminar:
            st.warning("Marca la casilla para confirmar la eliminación.")


# Si el archivo no está disponible, la búsqueda sigue funcionando.
with organizacion:
    # Los avisos se muestran después de volver a dibujar la pantalla.
    if st.session_state.pop("borrado_completo", False):
        st.success("Perfil eliminado.")
    if st.session_state.pop("guardado_completo", False):
        st.success("Perfil guardado en este equipo.")
    try:
        mostrar_organizacion()
    except sqlite3.Error:
        st.error("No se pudo acceder al perfil local. Revisa los permisos de la carpeta y vuelve a intentarlo.")
