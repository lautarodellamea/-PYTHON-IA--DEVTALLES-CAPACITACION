import requests


class NewsService:
  """Servicio para obtener noticias"""
  def __init__(self, api_key: str):
    self.api_key = api_key
    self.base_url = "https://newsapi.org/v2/top-headlines"

  def get_latest_news(self, from_date: str, q: str = "general"):
    """Obtener las noticias mas recientes"""
    params = {
      "apiKey": self.api_key,
      "from": from_date,
      "q": q,
      "sortBy": "popularity"
    }
    response = requests.get(self.base_url, params=params)
    data = response.json()

    if not data.get("articles"):
      return "No se encontraron noticias"
    
    article = data["articles"][0]
    return f""""
    {article.get("title", "")}
    {article.get("description", "")}
    {article.get("content", "")}
    """