import streamlit as st
import pandas as pd

st.set_page_config(page_title="Taller de streamlit",page_icon="📈")

st.title("📈 Taller: Pronóstico con Holt-Winters en Streamlit")

st.markdown("Esta app es una demo simple para taller: subes un archivo (CSV/Excel), eliges una columna numérica y generas un pronóstico con Holt-Winters.")


#ingresando documento
file = st.file_uploader("📤 Sube un CSV o Excel")

#si el usuario no ha subido archivo, entonces la pagina se detiene
if file is None:
    st.stop()

#leer archivos

name = file.name.lower()
#leer como excel si es que acaba en .xlsx
if name.endswith(".csv"):
    df = pd.read_csv(name)
else:
    xls = pd.ExcelFile(file)
    sheet = st.selectbox("Elije la hoja",xls.sheet_names)
    df = pd.read_excel(xls,sheet_name=sheet)

st.dataframe(df.head(5))

columnas = df.columns.tolist()
y_select = st.selectbox("Seleccionar la serie",columnas)

y = df[y_select]

st.sidebar.header("Parametros del modelo")
h = st.sidebar.number_input("¿Cuantos periodos quieres pronosticar?",value=24)
m = st.sidebar.number_input("Frecuencia de estacionalidad",value=12)
tremd = st.sidebar.selectbox("Tendencia",["add","mult","none"])
seasonal = st.sidebar.selectbox("Estacionalidad",["add","mult","none"])


run = st.sidebar.button("Ejecutar modelo")

if not run:
    st.stop()

#creando modelo
