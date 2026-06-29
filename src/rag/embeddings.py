from http import client
import math
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI( api_key=os.getenv("OPEN_API_KEY"))

def create_embeddings(text: str) -> list[float]:
    """Crea embeddings (vectores de numeros, de 1536 dimensiones) para un texto - convierte de texto a vector"""
    response = client.embeddings.create(
        model="text-embedding-3-small", # si es algo mas estructurado con demasiada demanda pasariamos a text-embedding-3-large pero cais siempre el small es suficiente para lo que queremos hacer (app pequeñas, medianas)
        input=text,
        )

    return response.data[0].embedding

if __name__ == "__main__":
    text = "Hola, como estas?"
    embeddings = create_embeddings(text)
    print(embeddings)