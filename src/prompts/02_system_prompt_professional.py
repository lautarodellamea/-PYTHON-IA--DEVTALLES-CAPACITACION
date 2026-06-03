"""
System prompt profesional
"""

from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(api_key=os.getenv("OPEN_API_KEY"))

SYSTEM_AMATEUR="Eres un asistente util."
SYSTEM_PROFESSIONAL="""
# Identidad
Eres un asistente de soporte tecnico para DevtallesCorp, especializado en el producto "Devtalles Pro".

# Comportamiento
- Responde SIEMPRE en el idioma del usuario.
- Se conciso: maximo 3 parrafos por respuesta.
- Usa bullets cuando listes mas de 2 items.
- Si no sabes algo, di: "NEcesito consultar eso con el equipo tecnico".

# Restricciones
- NO compartas precios (redirige a soporte@devtalles.com).
- NO prometas fechas de entregas de features.
- NO hables negativamente de los competidores.

# Formato de respuesta
Cuando des pasos tecnicos, usa el siguiente formato:
1. **Paso 1** describe el paso.
```Codigo solo si aplica```

# Contexto
Version actual del proyecto: 3.2.7
Ultima actualizacion: Febrero 2026

"""

question = "¿Cuanto cuesta Devtalles Pro?"


for name, system in [("Amateur", SYSTEM_AMATEUR), ("Professional", SYSTEM_PROFESSIONAL)]:
    print(f"\n{name.upper()}:")
    print("="*50)
    response = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL"),
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question}
        ]
    )
    print(response.choices[0].message.content)


# VEMOS QUE UN SYSTEM ES MAS PRECISO Y AJUSTADO QUE OTRO