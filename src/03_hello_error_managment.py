from openai import OpenAI, AuthenticationError, RateLimitError, APIConnectionError
from dotenv import load_dotenv
import os

load_dotenv()

# crearemos una funcion que llama a la API de OpenAI y con manejo de errores
def call_ai(question: str) -> str:
  """ Llama a la API de OpenAI y devuelve la respuesta """
  client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))

  try:
    response = client.chat.completions.create(
      model=os.getenv("OPENAI_MODEL"),
      messages=[
        {
          "role": "user",
          "content": question
        }
      ],
      max_tokens=500, # palabras maximas que puede generar la API
      temperature=0.7 # temperatura (0.0 a 1.0) 0.0 = mas predecible, 1.0 = mas aleatorio - 0=deterministico, 2=creativo, 3=caotico 
    )

    return response.choices[0].message.content

  except AuthenticationError as e:
    print(f"APIKEY invalido, verifique su archivo .env: {e}")
    raise SystemExit(1) # 1 sale del programa, 0 sigue ejecutandose
  except RateLimitError as e:
    print(f"Limite de velocidad alcanzado, espera un momento: {e}")
    raise
  except APIConnectionError as e:
    print(f"Sin conexion a la API. Revisa tu internet: {e}")
  except Exception as e:
    print(f"Error inesperado: {type(e).__name__}: {e}")
    raise

# el if __name__ == "__main__" es para que el codigo se ejecute solo si se ejecuta directamente este archivo, sin necesidad de mande a llamar.
if __name__ == "__main__":
  response = call_ai("¿Cual es la capital de Buenos Aires?")
  print(f"Respuesta AI: {response}")