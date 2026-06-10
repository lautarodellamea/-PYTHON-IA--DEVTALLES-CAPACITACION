"""
Helper para lcrear y ejecutar la llamada a la API de OpenAI
"""
from pathlib import Path

from openai import OpenAI, omit
from dotenv import load_dotenv
import os

# .env en la raíz del proyecto (dos niveles arriba de helpers/)
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))

def call_ai(messages: list, temperature: float = 0.1, response_format: str = "text") -> str:
    """Llama a la API de OpenAI y devuelve la respuesta"""
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=messages,
        temperature=temperature,
        response_format={"type": response_format} # formato de respuesta

        
    )
    return response.choices[0].message.content


def call_ai_tools(messages: list, temperature: float = 0.1, response_format: str = "text", tools: list = omit, tool_choice: str = "auto") -> str:
    """Llama a la API de OpenAI y devuelve la respuesta con tool"""
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=messages,
        temperature=temperature,
        response_format={"type": response_format},  # formato de respuesta
        tools=tools,
        tool_choice=tool_choice,
    )
    return response.choices[0].message

