import streamlit as st

# Muestra el título y pide los cinco datos que describen a la organización.
st.set_page_config(page_title="GrantRadar")
st.title("GrantRadar")
st.header("Perfil de la organización")
st.write("Completa los cinco campos para guardar el perfil durante esta sesión.")

with st.form("perfil_organizacion"):
    perfil = {
        "Misión": st.text_area("Misión"),
        "Ubicación": st.text_input("Ubicación"),
        "Industria": st.text_input("Industria"),
        "Población atendida": st.text_input("Población atendida"),
        "Tipo de proyecto": st.text_input("Tipo de proyecto"),
    }
    guardar = st.form_submit_button("Guardar perfil", type="primary")

# Quita espacios sobrantes y guarda el perfil solo si todos los campos tienen texto.
if guardar:
    perfil = {campo: valor.strip() for campo, valor in perfil.items()}
    campos_vacios = [campo for campo, valor in perfil.items() if not valor]
    if campos_vacios:
        st.error("Completa estos campos: " + ", ".join(campos_vacios) + ".")
    else:
        st.session_state["perfil_guardado"] = perfil

# Presenta el último perfil completo y muestra sus valores como texto literal.
if "perfil_guardado" in st.session_state:
    st.header("Resumen del perfil")
    for campo, valor in st.session_state["perfil_guardado"].items():
        st.subheader(campo)
        st.text(valor, width="stretch")
