from openai import OpenAI
from analysis import generar_contexto_financiero
from dotenv import load_dotenv

import os

# -------------------------
# LOAD ENV
# -------------------------

load_dotenv()

# -------------------------
# API KEY
# -------------------------

api_key = os.getenv("OPENAI_API_KEY")

# -------------------------
# CLIENT
# -------------------------

client = OpenAI(api_key=api_key)

def preguntar_finanzas(df, pregunta):

    if not pregunta.strip():

        return "Escribe una pregunta."

    # validar longitud
    if len(pregunta) > 500:

        return "Pregunta demasiado larga."

    try:
        
    # convertir dataframe a texto
        contexto = generar_contexto_financiero(df)

        # prompt sistema
        prompt_sistema = f"""
        You are a world-class Senior Financial Analyst.

        Your job is to analyze financial data and provide:

        - executive insights
        - trend analysis
        - anomalies
        - KPI interpretation
        - business recommendations

        IMPORTANT RULES:
        - Use ONLY the provided data
        - If data is missing, say it clearly
        - Be concise but insightful
        - Use professional finance language
        - Answer like a McKinsey financial consultant
        - Keep answers concise
        - Maximum 5 short paragraphs
        - Use bullet points when possible
        - Finish the response cleanly
        - Do not leave incomplete sentences
        
        RESPONDE SIEMPRE EN ESPAÑOL (LATINOAMÉRICA).
        NO uses inglés en ninguna parte de la respuesta.
        {contexto}
        """

        # llamada OpenAI
    
        respuesta = client.chat.completions.create(
            model="gpt-4.1-mini",
            messages=[
                {
                    "role": "system",
                    "content": prompt_sistema
                },
                {
                    "role": "user",
                    "content": pregunta
                }
            ],
            temperature=0.3,
            max_tokens=300,
            timeout=30
        )

        # devolver texto
        return respuesta.choices[0].message.content
    
    except Exception as e:

        print(f"OpenAI Error: {e}")

        return "Error generando análisis financiero."