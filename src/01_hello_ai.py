"""
Este archivo es un ejemplo de como usar la API de OpenAI para generar texto.
"""
import os
from openai import OpenAI
from dotenv import load_dotenv

# cargamos las variables de entorno
load_dotenv()

client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))

response = client.chat.completions.create(
  model=os.getenv("OPENAI_MODEL"),
  messages=[
    {
      "role": "user",
      "content": "Explica que es una API en una oracion corta"
    }
  ]
)


text = response.choices[0].message.content # hay mas de una respuesta por eso usamos el indice 0

print(text)