# 🤖 FastAPI Agenda Agent

Un agente inteligente basado en **FastAPI** y **GPT** que gestiona tu agenda con **Google Calendar**.  
Actualmente puede:
- Leer los próximos eventos en tu calendario.
- Crear nuevos eventos si se lo pides en lenguaje natural.
- Guardar y recuperar un historial corto de conversaciones.

---
📌 Endpoints principales
POST /message

Envía un mensaje al agente.

Ejemplo de request:

`{
  "user_id": "123",
  "message": "¿Qué eventos tengo mañana?"
}
`

Ejemplo de response:

`{
  "response": "Tienes una reunión mañana a las 10:00 AM"
}`
---
## 🚀 Tecnologías
- [FastAPI](https://fastapi.tiangolo.com/)
- [OpenAI API](https://platform.openai.com/)
- [Google Calendar API](https://developers.google.com/calendar)
- Python 3.12

---

## 📂 Estructura del proyecto
fastapi-agent/
*     main.py # entrypoint FastAPI
*     reasoning.py # lógica del agente (LLM)
*     calendar.py # integración con Google Calendar
*     memory.py # memoria simple de mensajes
*     requirements.txt # dependencias
*     .env.example # ejemplo de configuración
*     README.md # documentación
