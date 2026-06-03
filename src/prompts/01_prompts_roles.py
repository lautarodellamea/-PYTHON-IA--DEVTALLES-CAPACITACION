"""
Roles en prompts
"""

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))


def show_roles():
    """Muestra los roles disponibles"""
    print("Roles disponibles:")
    print("="*50)
    print("Rol: User. (Sin rol system)")
    print("-"*50)

    response_1 = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=[
            {
                "role": "user",
                "content": "¿Cuanto es 2 + 2?"
            }
        ]
    )

    print(f"Respuesta 1: {response_1.choices[0].message.content}\n")


    print("="*50)
    print("Rol: System")
    print("-"*50)

    response_2 = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=[
            {
                # Le decimos como queremos qu interactue
                "role": "system",
                "content": """
                Eres un matematico gruñon que contesta preguntas simples con desden pero precision absoluta.
                Siempre incluyes un comentario sobre lo basico que es la pregunta.
                """
            },
            {
                "role": "user",
                "content": "¿Cuanto es 2 + 2?"
            }
        ]
    )

    print(f"Respuesta 2: {response_2.choices[0].message.content}\n")


    print("="*50)
    print("Rol: Asistant - Clasificador de sentimientos")
    print("-"*50)

    response_3 = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=[
            {
                # Le decimos como queremos qu interactue
                "role": "system",
                "content": "Eres un clasificador de sentimientos."
                "Respondes solo con: POSITIVO, NEGATIVO o NEUTRO"
            },
            {
                "role": "user",
                "content": "Me encanta el helado de chocolate"
            },
            # Respuesta previa del asistente. Se usa para dar contexto o ejemplos
            # del formato de respuesta esperado en la conversación.
            {
                "role": "assistant",
                "content": "POSITIVO"
            },
            {
                "role": "user",
                "content": "El clima es templado"
            },
            # Respuesta previa del asistente. Se usa para dar contexto o ejemplos
            # del formato de respuesta esperado en la conversación.
            {
                "role": "assistant",
                "content": "NEUTRO"
            },
             {
                "role": "user",
                "content": "Odio los lunes"
            },
            # Respuesta previa del asistente. Se usa para dar contexto o ejemplos
            # del formato de respuesta esperado en la conversación.
            {
                "role": "assistant",
                "content": "NEGATIVO"
            },


            # VEMOS QUE VA A RESPONDER A ESTO GRACIAS A LO QUE LE DIJIMOS EN EL ROLE SYSTEM Y LAS RESPUESTAS PREVIAS DEL ASISTENTE.
            {
                "role": "user",
                "content": "Me encanta n8n"
            },
        ]
    )

    print(f"Sentimiento: {response_3.choices[0].message.content}\n")

# Al llamar a este archivo directamente, se ejecutará lo que esta dentro de este if
if __name__ == "__main__":
    show_roles()