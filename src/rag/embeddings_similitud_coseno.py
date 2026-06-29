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


def cosine_similarity(vector_a: list[float], vector_b: list[float]) -> float:
   """Calcula que tan similares son dos vectores"""
   dot_product = sum(a * b for a, b in zip(vector_a, vector_b)) # el zip es para iterar sobre los dos vectores a la vez

   magnitude_a = math.sqrt(sum(a ** 2 for a in vector_a))
   magnitude_b = math.sqrt(sum(b ** 2 for b in vector_b))

   if magnitude_a == 0 or magnitude_b == 0:
      return 0.0 # si uno de los vectores es 0, la similitud es 0

   return dot_product / (magnitude_a * magnitude_b)


if __name__ == "__main__":
    text = "Té"
    embeddings = create_embeddings(text)
    print(embeddings)

    text2 = "Café"
    embeddings2 = create_embeddings(text2)
    print(embeddings2)

    similarity = cosine_similarity(embeddings, embeddings2)
    print(similarity)