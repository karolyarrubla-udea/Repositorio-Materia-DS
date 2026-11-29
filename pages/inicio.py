
import streamlit as st
import pandas as pd
from src.data import cargar_datos

st.set_page_config(layout="wide")

st.image("assets/logo.jpg", width=180)

st.title("🌱 Visualizador de Productividad Agrícola")

st.write(
    "Aplicación desarrollada para el curso de Algoritmos "
    "y Programación de la Universidad de Antioquia."
)

# Cargar datos
df = cargar_datos()

# Presentación
st.subheader("¿Qué es V.P. Agrícola?")

st.write(
    "Es una aplicación que permite explorar información "
    "sobre la producción agrícola en Colombia mediante "
    "tablas, filtros, gráficos y un juego interactivo."
)

# Información de los datos
st.subheader("Nuestros datos")

st.write(
    "El conjunto de datos contiene información sobre "
    "productos agrícolas, departamentos, años, "
    "áreas sembradas y cosechadas, producción y rendimiento."
)

# Indicadores generales
st.subheader("Indicadores generales")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Registros", f"{len(df):,}")

with col2:
    st.metric("Departamentos", df["Departamento"].nunique())

with col3:
    st.metric("Productos agrícolas", df["Producto"].nunique())

# Funcionalidades
st.subheader("¿Qué puedes hacer?")

st.write("""
- **Explorar:** consultar y filtrar datos agrícolas.
- **Jugar:** participar en retos sobre producción agrícola.
- **Mis datos:** consultar resultados y estadísticas de juego.
""")

# Equipo 
st.subheader("Creadores del proyecto")

col_k, col_j = st.columns(2, gap="large")

with col_k:
    st.image("assets/karoly.jpeg", width=160)
    st.markdown("**Karoly Arrubla Rojas**")
    st.write("**Programa:** Ingeniería Industrial")
    st.write(
        "**Vínculo académico:** Estudiante de Ingeniería Industrial, Facultad de "
        "Ingeniería, Universidad de Antioquia. Tecnóloga en Gestión de Empresas "
        "Agropecuarias."
    )
    st.write(
        "**Habilidades:** Tecnóloga en gestión de empresas agropecuarias que hoy "
        "cursa Ingeniería Industrial. Conoce cómo funciona una empresa del sector "
        "agropecuario y combina esa mirada con el análisis de datos."
    )
    st.markdown(
        "- **Análisis de datos con Python:** ha tomado cursos de análisis de datos "
        "y programación en Python, y maneja los conceptos básicos.\n"
        "- **Tecnología e interfaces:** facilidad para entender cualquier interfaz y "
        "la administración de distintos sistemas operativos.\n"
        "- **Tecnologías emergentes:** buen manejo de computadores y de herramientas "
        "tecnológicas nuevas.\n"
        "- **Visión agropecuaria:** conocimiento del sector agrícola, útil para "
        "interpretar los datos de este proyecto."
    )

with col_j:
    st.image("assets/jose.jpg", width=160)
    st.markdown("**Jose Luis Correa Salazar**")
    st.write("**Programa:** Ingeniería Industrial")
    st.write(
        "**Vínculo académico:** Estudiante de Ingeniería Industrial."
    )
    st.write(
        "**Habilidades:** Habilidades en Automatización de Procesos con Python, "
        "Análisis de datos con SQL y proyectos de Inteligencia de Negocio, con "
        "fortalezas trabajando en equipos multidisciplinarios en la industria "
        "de las telecomunicaciones y el sector microfinanciero."
    )
    st.markdown(
        "- **Automatización de procesos con Python:** habilidades en "
        "automatización de procesos usando Python.\n"
        "- **Análisis de datos con SQL:** experiencia en análisis de datos "
        "con SQL.\n"
        "- **Inteligencia de negocio:** participación en proyectos de "
        "Inteligencia de Negocio.\n"
        "- **Trabajo multidisciplinario:** fortalezas en equipos "
        "multidisciplinarios en telecomunicaciones y sector microfinanciero.\n"
        "- **Intereses actuales:** interesado en GIS y Open Finance aplicado "
        "a la inclusión financiera en Colombia."
    )

# Créditos y licencia
st.subheader("Créditos y licencia")

st.write(
    "Desarrollado por estudiantes de Ingeniería Industrial "
    "de la Universidad de Antioquia."
)
st.write("Fuente de datos: Agronet.")
st.markdown(
    "Licencia del software: "
    "[MIT (Open Source Initiative)](https://opensource.org/license/mit) | "
    "[Archivo LICENSE.md en GitHub]"
    "(https://github.com/karolyarrubla-udea/Repositorio-Materia-DS/blob/main/LICENSE.md)"
)

st.subheader("Fuente de información")

st.write(
    "Los datos utilizados en esta aplicación fueron obtenidos "
    "del portal Agronet, en su sección de estadísticas agrícolas."
)

st.markdown(
    "[Consultar fuente original]"
    "(https://agronet.gov.co/estadisticas/agricola)"
)
