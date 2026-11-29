
import random
import pandas as pd
import streamlit as st
from src.data import cargar_datos

st.set_page_config(layout="wide")

st.title("🌱 ¿Qué cultivo produce más?")
st.write("Pon a prueba tus conocimientos sobre la producción agrícola en Colombia.")

# Cargar los datos
df = cargar_datos()

# Calcular la producción total por producto
produccion = df.groupby("Producto")["Producción"].sum()

# Preparar las variables del juego
if "puntaje" not in st.session_state:
    st.session_state.puntaje = 0

if "pregunta" not in st.session_state:
    st.session_state.pregunta = 1

if "opciones" not in st.session_state:
    st.session_state.opciones = []

if "respuesta" not in st.session_state:
    st.session_state.respuesta = None

if "partidas" not in st.session_state:
    st.session_state.partidas = []

# Función para generar una pregunta
def nueva_pregunta():
    productos = produccion.index.tolist()
    st.session_state.opciones = random.sample(productos, 2)
    st.session_state.respuesta = None


# Función para comprobar la respuesta
def responder(producto):
    opcion1, opcion2 = st.session_state.opciones

    if produccion[opcion1] >= produccion[opcion2]:
        correcto = opcion1
    else:
        correcto = opcion2

    if producto == correcto:
        st.session_state.puntaje += 1
        st.session_state.respuesta = "¡Correcto! 🎉"
    else:
        st.session_state.respuesta = f"Incorrecto. La respuesta era {correcto}."


# Iniciar el juego
if not st.session_state.opciones:
    nueva_pregunta()

st.divider()

# Mostrar la pregunta
st.subheader(f"Pregunta {st.session_state.pregunta} de 5")
st.metric("Puntaje actual", st.session_state.puntaje)

opcion1, opcion2 = st.session_state.opciones

st.write("**¿Cuál de estos productos tiene mayor producción total registrada?**")

col1, col2 = st.columns(2)

with col1:
    if st.button(opcion1, use_container_width=True,
                 disabled=st.session_state.respuesta is not None):
        responder(opcion1)
        st.rerun()

with col2:
    if st.button(opcion2, use_container_width=True,
                 disabled=st.session_state.respuesta is not None):
        responder(opcion2)
        st.rerun()

# Mostrar resultado
if st.session_state.respuesta is not None:

    st.info(st.session_state.respuesta)

    st.write(f"{opcion1}: {produccion[opcion1]:,.2f}")
    st.write(f"{opcion2}: {produccion[opcion2]:,.2f}")

    if st.session_state.pregunta < 5:

        if st.button("Siguiente pregunta"):
            st.session_state.pregunta += 1
            nueva_pregunta()
            st.rerun()

    else:
        # Guardar el resultado una sola vez
        if "partida_guardada" not in st.session_state:
            st.session_state.partida_guardada = False

        if not st.session_state.partida_guardada:
            st.session_state.partidas.append(st.session_state.puntaje)
            st.session_state.partida_guardada = True

        st.success(f"¡Partida terminada! Puntaje: {st.session_state.puntaje}/5")

        if st.button("Jugar de nuevo"):
            st.session_state.puntaje = 0
            st.session_state.pregunta = 1
            st.session_state.partida_guardada = False
            nueva_pregunta()
            st.rerun()

#Implementación despues de sugerencias 
st.divider()
st.subheader("🤖 Reto rápido de 3 cultivos")
st.write("Elige entre 3 productos cuál crees que tiene mayor producción total acumulada (3 rondas por partida).")

RONDAS_RETO = 3

if "reto_opciones" not in st.session_state:
    st.session_state.reto_opciones = random.sample(produccion.index.tolist(), 3)

if "reto_resultado" not in st.session_state:
    st.session_state.reto_resultado = None

if "reto_ronda" not in st.session_state:
    st.session_state.reto_ronda = 1

if "reto_puntaje" not in st.session_state:
    st.session_state.reto_puntaje = 0

if "reto_guardado" not in st.session_state:
    st.session_state.reto_guardado = False

st.caption(f"Ronda {st.session_state.reto_ronda} de {RONDAS_RETO} | Aciertos del reto: {st.session_state.reto_puntaje}")

reto_cols = st.columns(3)
for i, prod in enumerate(st.session_state.reto_opciones):
    with reto_cols[i]:
        if st.button(
            prod,
            key=f"reto_{i}_{prod}",
            use_container_width=True,
            disabled=st.session_state.reto_resultado is not None,
        ):
            mejor_prod = max(st.session_state.reto_opciones, key=lambda x: produccion[x])
            if prod == mejor_prod:
                st.session_state.reto_puntaje += 1
                st.session_state.reto_resultado = f"¡Bien! {prod} es el de mayor producción entre los 3."
            else:
                st.session_state.reto_resultado = f"Casi: el mayor de los 3 era {mejor_prod}."
            st.rerun()

if st.session_state.reto_resultado is not None:
    st.info(st.session_state.reto_resultado)
    for prod in st.session_state.reto_opciones:
        st.write(f"- {prod}: {produccion[prod]:,.2f}")

    if st.session_state.reto_ronda < RONDAS_RETO:
        if st.button("Siguiente ronda del reto", key="siguiente_ronda_reto"):
            st.session_state.reto_ronda += 1
            st.session_state.reto_opciones = random.sample(produccion.index.tolist(), 3)
            st.session_state.reto_resultado = None
            st.rerun()
    else:
        if not st.session_state.reto_guardado:
            st.session_state.partidas.append(st.session_state.reto_puntaje)
            st.session_state.reto_guardado = True

        st.success(f"¡Reto terminado! Puntaje registrado: {st.session_state.reto_puntaje}/{RONDAS_RETO}")

        if st.button("Jugar reto de nuevo", key="reiniciar_reto"):
            st.session_state.reto_ronda = 1
            st.session_state.reto_puntaje = 0
            st.session_state.reto_guardado = False
            st.session_state.reto_opciones = random.sample(produccion.index.tolist(), 3)
            st.session_state.reto_resultado = None
            st.rerun()
