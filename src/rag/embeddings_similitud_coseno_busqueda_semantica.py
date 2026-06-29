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


def demostrate_semantic_simirarity():
  """Demuestra la similitud semantica entre dos textos"""

  # Pregunta
  # base_phrase = "¿Cómo puedo reiniciar el servidor?"
  base_phrase = input("Ingrese la pregunta: ")

  # Documentos
  candidates = [
        "Para reiniciar el servidor ejecuta: sudo systemctl restart nginx", 
        "Puedes reboot el proceso con el comando service stop/start",       
        "The server restart procedure is documented in section 4.2",         
        "La pizza margarita lleva tomate, mozzarella y albahaca",           
        "Los gatos domésticos duermen un promedio de 16 horas al día",       
        "Para apagar el servidor usa: sudo shutdown -h now",                
    ]

  print("calculando embeddings...")

  base_embedding = create_embeddings(base_phrase)
  results = []

  for phrase in candidates:
    candidate_embedding = create_embeddings(phrase)
    similarity = cosine_similarity(base_embedding, candidate_embedding)
    results.append((similarity, phrase))

  results.sort(reverse=True) # ordenar por mayor similitud
  
  print(f"\nPregunta: {base_phrase}")
  print(f"\nResultados ordenados por similitud semantica:")
  for similarity, phrase in results:
    bar = "█" * int(similarity * 40)
    relevance = "RELEVANTE" if similarity > 0.5 else "NO RELEVANTE"

    print(f"{similarity:.3f} - {bar}")
    print(f"{relevance} - {phrase[:50]}...")



if __name__ == "__main__":
    text = "Té"
    # embeddings = create_embeddings(text)
    # print(embeddings)

    # text2 = "Café"
    # embeddings2 = create_embeddings(text2)
    # print(embeddings2)

    # similarity = cosine_similarity(embeddings, embeddings2)
    # print(similarity)

    demostrate_semantic_simirarity()