from openai import OpenAI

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

    # convertir dataframe a texto
    contexto = df.head(20).to_string()

    # prompt sistema
    prompt_sistema = f"""
    Eres un Senior Financial Analyst.

    Analiza estos datos financieros:

    {contexto}

    Responde:
    - profesionalmente
    - claramente
    - usando SOLO los datos
    """

    # llamada OpenAI
    try:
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
            ]
        )

        # devolver texto
        return respuesta.choices[0].message.content
    
    except Exception as e:

        return f"Error OpenAI: {str(e)}"