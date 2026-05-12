import pandas as pd

# -------------------------
# TOTAL REVENUE
# -------------------------

def calcular_total_revenue(df):

    return df["Revenue"].sum()

# -------------------------
# AVERAGE REVENUE
# -------------------------

def calcular_average_revenue(df):

    return df["Revenue"].mean()

# -------------------------
# TOTAL COST
# -------------------------

def calcular_total_cost(df):

    return df["Cost"].sum()

# -------------------------
# MARGIN
# -------------------------

def calcular_margin(df):

    revenue = df["Revenue"].sum()

    cost = df["Cost"].sum()

    margin = (revenue - cost) / revenue

    return margin

# -------------------------
# VALIDAR DATAFRAME
# -------------------------

def validar_dataframe(df):

    columnas_requeridas = [
        "Revenue",
        "Cost"
    ]

    # dataframe vacío
    if df.empty:
        return False, "El Excel está vacío"

    # columnas faltantes
    columnas_faltantes = [
        col for col in columnas_requeridas
        if col not in df.columns
    ]

    if columnas_faltantes:

        return (
            False,
            f"Faltan columnas: {columnas_faltantes}"
        )

    # validar tipos numéricos
    for col in ["Revenue", "Cost"]:

        if not pd.api.types.is_numeric_dtype(df[col]):

            return (
                False,
                f"La columna {col} debe ser numérica"
            )
    # validar nulos
    if df["Revenue"].isnull().any():

        return (
            False,
            "La columna Revenue contiene valores vacíos"
        )

    if df["Cost"].isnull().any():

        return (
            False,
            "La columna Cost contiene valores vacíos"
        )

    # todo OK
    return True, "OK"

def generar_contexto_financiero(df):

    revenue = df["Revenue"].sum()
    cost = df["Cost"].sum()

    return f"""
    Revenue: {revenue:,.0f}
    Cost: {cost:,.0f}
    Margin: {(revenue - cost) / revenue:.2%}
    """