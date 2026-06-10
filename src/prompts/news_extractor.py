"""
News Extractor
"""

import json
import os

from dotenv import load_dotenv
from src.helpers.ai_client import call_ai
from src.services.news_service import NewsService

load_dotenv()

def run_news_extractor():
  print("\nExtractor de noticias\n")
  print("="*40)

  # podriamos usar una api apra obtener noticias y que esto sea dinamico
  # https://newsapi.org/
  # news = """
  # Apple anunció hoy que Tim Cook presentará el nuevo iPhone 17 Pro
  # el próximo 15 de septiembre de 2025 en Cupertino, California.
  # El dispositivo costará desde $1,199 USD y contará con chip A19.
  # """

  # usemos la api de newsapi
  news_service = NewsService(api_key=os.getenv("NEWS_APIKEY"))
  news = news_service.get_latest_news(from_date="2026-06-04", q="Apple")

  response_extractor = call_ai([
        {
            "role": "system",
            "content": """Eres un extractor de información de noticias. Si la noticia está en otro idioma traduce al Español.
                Extrae entidades y devuelve SOLO JSON válido con esta estructura:
                {
                    "empresa": string,
                    "persona": string,
                    "producto": string,
                    "noticia_destacada": string,
                    "palabras_clave": string,
                    "fecha": string (formato ISO: YYYY-MM-DD),
                    "lugar": string,
                    "precio_usd": number or null
                }"""
        },
        {"role": "user", "content": news}
    ],
        0.1,
        "json_object",
    )

  extract_entities = json.loads(response_extractor)
  for key, value in extract_entities.items():
      print(f"{key}: {value}")






