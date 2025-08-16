import os
from dotenv import load_dotenv
from openai import OpenAI

# Cargar variables de entorno
load_dotenv()

# Crear cliente OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Prompt del sistema (contexto fijo)
SYSTEM_PROMPT = """
Eres un asistente personal inteligente.
Tienes acceso a herramientas: memoria de tareas y calendario.
Responde en español de manera clara y concisa.
Mira los próximos eventos del usuario y sugiere recordatorios.
Si el usuario pide agendar un evento, responde con JSON como:
    {{
      "action": "create_event",
      "title": "...",
      "start_time": "...",
      "end_time": "...",
      "description": "..."
    }}
    De lo contrario, devuelve solo la respuesta en texto.
"""

def ask_llm(user_input, short_term_memory):
    """
    user_input: mensaje actual del usuario
    short_term_memory: lista de mensajes anteriores del usuario (historial)
    """
    # Construir lista de mensajes para la nueva API
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    # Agregar historial de usuario
    for msg in short_term_memory:
        messages.append({"role": "user", "content": msg})

    # Mensaje actual
    messages.append({"role": "user", "content": user_input})

    # Llamada al modelo
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    content = response.choices[0].message.content

    # Intentamos parsear JSON si el LLM devolvió acción
    try:
        import json
        action = json.loads(content)
        if "action" not in action:
            action = None
    except:
        action = None

    return content, action
