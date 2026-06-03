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
      "content": "Di hola en tres idiomas diferentes"
    }
  ]
)


text = response.choices[0].message.content

print(text)


""" Uso de tokens y costos """
print("\n--Uso de tokens--")
print(f"Tokens de entrada: {response.usage.prompt_tokens}")
print(f"Tokens de salida: {response.usage.completion_tokens}")
print(f"Total de tokens: {response.usage.total_tokens}")

# expresado en millones de tokens
# el 0.15 lo saco de la pagina de openai: https://openai.com/api/pricing/
cost_input = (response.usage.prompt_tokens / 1_000_000) * 0.15
cost_output = (response.usage.completion_tokens / 1_000_000) * 0.6
cost_total = cost_input + cost_output

print(f"Costo de entrada: ${cost_input:.6f} USD")
print(f"Costo de salida: ${cost_output:.6f} USD")
print(f"Costo total aproximado: ${cost_total:.6f} USD")

print(f"\nID de la respuesta: ", response.id)
print(f"Modelo usado: {response.model}")