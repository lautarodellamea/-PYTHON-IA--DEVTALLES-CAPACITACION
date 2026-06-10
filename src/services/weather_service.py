import requests

class WeatherService:

  def get_coordinates(self, city: str):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    params= {
      "name": city,
      "count": 1,
      "language": "es", # importante pasarle la ciudad en español sino me tirara que no encuentra nada
    }


    response = requests.get(url, params=params)
    data = response.json()

    if not data.get("results"):
      return None, None # si no encuentra la ciudad, devolvemos None, None

    return data["results"][0]["latitude"], data["results"][0]["longitude"]


  def get_current_weather_by_city(self, city: str):
    latitude, longitude = self.get_coordinates(city)
    if not latitude or not longitude:
      return None

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
      "latitude": latitude,
      "longitude": longitude,
      "current_weather": True,
      "timezone": "auto",
    }


    response = requests.get(url, params=params)
    data = response.json()

    return data.get("current_weather", {})

