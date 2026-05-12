import streamlit as st
import pandas as pd
import plotly.express as px

from analysis import (
    calcular_total_revenue,
    calcular_average_revenue,
    calcular_total_cost,
    calcular_margin,
    validar_dataframe
)

from ai import preguntar_finanzas
# -------------------------
# PAGE CONFIG
# -------------------------

st.set_page_config(
    page_title="AI Financial Analyst",
    page_icon="📊",
    layout="wide"
)
# -------------------------
# SIDEBAR
# -------------------------

with st.sidebar:

    st.title("📊 AI Financial Analyst")

    st.markdown("---")

    st.write("Financial Intelligence Platform")
    st.warning(
        "El archivo debe contener columnas Revenue y Cost"
    )
    

    archivo = st.file_uploader(
        "Sube tu Excel",
        type=["xlsx", "xls"]
    )

# -------------------------
# HEADER
# -------------------------

st.title("📈 Financial Dashboard")

st.caption(
    "Analiza métricas financieras usando IA"
)

st.markdown("---")


# -------------------------
# IF FILE
# -------------------------

if archivo is not None:

    try:

        df = pd.read_excel(archivo)

    except Exception as e:

        st.error(
            f"Error leyendo el archivo: {e}"
        )

        st.stop()

    # VALIDAR
    valido, mensaje = validar_dataframe(df)

    if not valido:

        st.error(mensaje)

        st.stop()

    # seguir app normalmente
#########################################################  REVISAR      
    if len(df) > 100000:

        st.warning(
            "Archivo muy grande. Puede tardar."
        )
    st.success("Archivo cargado correctamente")
    
#########################################################  REVISAR      
    # KPIs

    total_revenue = calcular_total_revenue(df)

    average_revenue = calcular_average_revenue(df)

    total_cost = calcular_total_cost(df)

    margin = calcular_margin(df)

    # KPI ROW
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Revenue",
            f"${total_revenue:,.0f}"
        )

    with col2:
        st.metric(
            "Average Revenue",
            f"${average_revenue:,.0f}"
        )

    with col3:
        st.metric(
            "Total Cost",
            f"${total_cost:,.0f}"
        )

    with col4:
        st.metric(
            "Margin",
            f"{margin:.2%}"
        )

    st.markdown("---")

    # CHARTS
    left, right = st.columns(2)

    with left:

        fig_rev = px.bar(
            df,
            x=df.columns[0],
            y="Revenue",
            title="Revenue"
        )

        st.plotly_chart(
            fig_rev,
            use_container_width=True
        )

    with right:

        fig_cost = px.bar(
            df,
            x=df.columns[0],
            y="Cost",
            title="Cost"
        )

        st.plotly_chart(
            fig_cost,
            use_container_width=True
        )

    # DATAFRAME
    st.markdown("## Financial Data")

    st.dataframe(
        df,
        use_container_width=True
    )

    st.markdown("---")


     # AI CHAT
    st.markdown("## 🤖 AI Financial Assistant")
    pregunta = st.chat_input(
        "Pregunta sobre los datos financieros..."
    )

    if pregunta:

        with st.chat_message("user"):
            st.write(pregunta)

        respuesta = preguntar_finanzas(
            df,
            pregunta
        )

        with st.chat_message("assistant"):
            st.write(respuesta)
