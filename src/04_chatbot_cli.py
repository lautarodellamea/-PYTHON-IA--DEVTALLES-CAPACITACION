"""
Proyecto: CLI Chatbot
"""
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Configuracion
MODEL = "gpt-4o-mini"

# Personalidad del chatbot
SYSTEM_PROMPT = """Eres un asistente técnico experto en Python e IA.
Eres directo, usas ejemplos de código cuando es relevante,
y respondes en el mismo idioma que el usuario.
Si no sabes algo, lo dices honestamente."""

# Costos de la API en USD
COSTO_INPUT_POR_MILLON = 0.15
COSTO_OUTPUT_POR_MILLON = 0.60

# Creamos la clase Chatbot
class Chatbot:

    # constructor, cada vez que mandemos a crear un objeto de la clase Chatbot, esto es lo que se va a inicializar
    def __init__(self, system_prompt: str = SYSTEM_PROMPT):
        self.client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))
        self.model = MODEL

        self.history: list[dict] = [
          {"role": "system", "content": system_prompt}
        ]

        self.total_tokens: int = 0
        self.total_cost: float = 0.0


    def chat(self, user_message: str) -> str:
        """Envia un mensaje y obtiene repuesta manteniendo el historial"""

        #  agregar el mensaje del usuario al historial
        self.history.append({
            "role": "user",   
            "content": user_message
        })


        # generar la respuesta
        response = self.client.chat.completions.create(
          model=self.model, # Modelo de la API
          messages=self.history, # el historial es el contexto del chat
          max_tokens=1000, # maximo de tokens que puede generar la API
          temperature=0.7
        )

        response_message = response.choices[0].message.content

        # agregar la respuesta del asistente al historial
        self.history.append({
          "role": "assistant",
          "content": response_message
        })

        self._update_cost(response.usage)

        return response_message

    # metodo privado, solo se puede usar dentro de la clase, nos sirve para actualizar los costos totales y llevar un registro de los costos
    def _update_cost(self, usage) -> None:
        """Caldula y acumula el costo de la llamada"""
        input_cost = (usage.prompt_tokens / 1_000_000) * COSTO_INPUT_POR_MILLON
        output_cost = (usage.completion_tokens / 1_000_000) * COSTO_OUTPUT_POR_MILLON
        
        self.total_tokens += usage.prompt_tokens + usage.completion_tokens
        self.total_cost += input_cost + output_cost

    # metodo publico, se puede usar fuera de la clase, nos sirve para mostrar las estadisticas del chatbot
    def show_stats(self) -> None:
        """Muestra las estadisticas del chatbot"""
        print(f"\n{'-' * 40}")
        print(f"\n--Sesion terminada--")
        print(f"\n*Estadisticas del chatbot*")
        print(f"  - Total de tokens: {self.total_tokens}")
        print(f"  - Total de costos: ${self.total_cost:.4f} USD")
        print(f"  - Turnos completados: {len(self.history) // 2}") # seria la cantidad de interacciones, cada interaccion tiene 2 mensajes, uno del usuario y uno del asistente
        print(f"\n{'-' * 40}")


# esta funcion es la que se ejecuta cuando se ejecuta el archivo dandole uso a todo lo creado
def main():
    """Función principal"""
    print("╔══════════════════════════════════════╗")
    print("║      Python IA Aplicada - Chatbot    ║")
    print("║  Escribe 'quit' o Ctrl+C para salir  ║")
    print("╚══════════════════════════════════════╝\n")

    # inicializamos el chatbot
    bot = Chatbot()

    try:
      while True:
        try:
          user_input = input("Usuario: ").strip()
          
        except EOFError: # este error ocurre cuando el usuario no manda nada, por ejemplo ctrl+d, ctrl+z, etc dependiendo el sistema operativo
          break
        
        if not user_input:
          continue

        if user_input.lower() in ["quit", "exit", "salir"]:
          break

        if user_input.lower() in ["stats", "estadisticas"]:
          bot.show_stats()
          continue

        if user_input.lower() == "/reset":
          bot.history = [bot.history[0]]
          print("\nHistorial reiniciado. Nueva conversacion iniciada.")
          continue

        print("\nAsistente: ", end="", flush=True)

        try:
          response = bot.chat(user_input)
          print(response)
          print(f"\nTokens acumulados: , {bot.total_tokens} | Costo: ${bot.total_cost:.4f} USD")

        except Exception as e:
          print(f"Error: {e}")

    except KeyboardInterrupt:
      print("\nSesion terminada por el usuario")
    finally:
      bot.show_stats()
      print("\nHasta la proxima!")

if __name__ == "__main__":
    main()