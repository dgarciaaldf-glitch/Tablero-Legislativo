import streamlit as st
import pandas as pd

# 1. Configuración de la página
st.set_page_config(page_title="Tablero Legislativo", layout="wide")
st.title("📊 Tablero de Control: Sistema Unificado de Análisis Legislativo")

# 2. Cargar datos
@st.cache_data
def load_data():
    df = pd.read_excel('Sistema Unificado de Análisis Legislativo (1) (1).xlsx', sheet_name='Base Unificada')
    # Limpieza básica de nombres de columnas
    df.columns = df.columns.str.strip() 
    return df

df = load_data()

# 3. Sidebar para filtros
st.sidebar.header("Filtros de Búsqueda")
semaforo = st.sidebar.multiselect("Filtrar por Semáforo:", options=df['Semáforo'].dropna().unique())
gp = st.sidebar.multiselect("Filtrar por Grupo Parlamentario:", options=df['GP'].dropna().unique())
materia = st.sidebar.multiselect("Filtrar por Materia:", options=df['MATERIA'].dropna().unique())

# 4. Aplicar filtros
df_filtrado = df.copy()
if semaforo:
    df_filtrado = df_filtrado[df_filtrado['Semáforo'].isin(semaforo)]
if gp:
    df_filtrado = df_filtrado[df_filtrado['GP'].isin(gp)]
if materia:
    df_filtrado = df_filtrado[df_filtrado['MATERIA'].isin(materia)]

# 5. Visualización de datos
st.write(f"Mostrando {len(df_filtrado)} registros")
st.dataframe(df_filtrado[['Año', 'Fecha presentación', 'INICIATIVA', 'SINOPSIS', 'PROMOVENTE', 'GP', 'TRÁMITE', 'Semáforo']])

# 6. Descarga de datos filtrados
csv = df_filtrado.to_csv(index=False).encode('utf-8')
st.download_button("Descargar datos filtrados (CSV)", csv, "datos_legislativos.csv", "text/csv")