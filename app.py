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
# =========================
# SESSION STATE INIT
# (clave para evitar reruns duplicados)
# =========================

if "df" not in st.session_state:
    st.session_state.df = None

if "insights_generated" not in st.session_state:
    st.session_state.insights_generated = False

if "last_question" not in st.session_state:
    st.session_state.last_question = None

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

# =========================
# LOAD FILE (CACHEADO)
# =========================
if archivo is not None and st.session_state.df is None:

    try:
        df = pd.read_excel(archivo)

        # guardar en session_state para evitar recargas
        st.session_state.df = df

    except Exception as e:
        st.error(f"Error leyendo el archivo: {e}")
        st.stop()


# si no hay dataframe, no seguimos
if st.session_state.df is None:
    st.info("Sube un archivo para comenzar.")
    st.stop()

df = st.session_state.df


# =========================
# VALIDACIÓN DATAFRAME
# =========================
valido, mensaje = validar_dataframe(df)

if not valido:
    st.error(mensaje)
    st.stop()


# warning si dataset grande
if len(df) > 100000:
    st.warning("Archivo muy grande. Puede tardar.")


st.success("Archivo cargado correctamente")
     
# =========================
# KPIs (ANALYTICS LAYER)
# =========================
total_revenue = calcular_total_revenue(df)
average_revenue = calcular_average_revenue(df)
total_cost = calcular_total_cost(df)
margin = calcular_margin(df)

# KPI UI
# =========================
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Revenue", f"${total_revenue:,.0f}")

with col2:
    st.metric("Average Revenue", f"${average_revenue:,.0f}")

with col3:
    st.metric("Total Cost", f"${total_cost:,.0f}")

with col4:
    st.metric("Margin", f"{margin:.2%}")


st.markdown("---")

# =========================
# CHARTS
# =========================
left, right = st.columns(2)

with left:

    fig_rev = px.bar(
        df,
        x=df.columns[0],
        y="Revenue",
        title="Revenue"
    )

    st.plotly_chart(fig_rev, width='stretch')


with right:

    fig_cost = px.bar(
        df,
        x=df.columns[0],
        y="Cost",
        title="Cost"
    )

    st.plotly_chart(fig_cost, width='stretch')

# =========================
# DATA TABLE
# =========================
st.markdown("## Financial Data")
st.dataframe(df, width='stretch')

st.markdown("---")


# =========================
# AI CHAT (CONTROLADO)
# =========================
st.markdown("## 🤖 AI Financial Assistant")

pregunta = st.chat_input("Pregunta sobre los datos financieros...")


if pregunta and pregunta != st.session_state.last_question:

    # evitar duplicación de requests
    st.session_state.last_question = pregunta

    # mostrar mensaje usuario
    with st.chat_message("user"):
        st.write(pregunta)

    # llamada a IA
    respuesta = preguntar_finanzas(df, pregunta)

    # mostrar respuesta
    with st.chat_message("assistant"):
        st.write(respuesta)


# =========================
# AI INSIGHTS BUTTON (CONTROLADO)
# =========================
if st.button("Generate AI Insights") and not st.session_state.insights_generated:

    st.session_state.insights_generated = True

    insights_prompt = """
    Generate a financial executive summary.

    Include:
    - 3 key insights
    - 2 financial risks
    - 2 business recommendations

    Use concise bullet points.
    Use professional finance language.
    """

    with st.spinner("Generating insights..."):

        insights = preguntar_finanzas(df, insights_prompt)

    st.markdown("## 📊 AI Insights")
    st.write(insights)


# =========================
# RESET INSIGHTS (UX CONTROL)
# =========================
if st.button("Reset Insights"):

    st.session_state.insights_generated = False
    st.success("Insights reseteados")