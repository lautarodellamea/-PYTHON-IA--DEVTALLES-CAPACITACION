"""
Helper para lcrear y ejecutar la llamada a la API de OpenAI
"""
from pathlib import Path

from openai import OpenAI
from dotenv import load_dotenv
import os

# .env en la raíz del proyecto (dos niveles arriba de helpers/)
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))

def call_ai(messages: list, temperature: float = 0.1) -> str:
    """Llama a la API de OpenAI y devuelve la respuesta"""
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=messages,
        temperature=temperature
    )
    return response.choices[0].message.content



# Esto nos ahorra tiempo y codigo repetido