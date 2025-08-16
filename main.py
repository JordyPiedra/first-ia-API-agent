from fastapi import FastAPI
from pydantic import BaseModel

from calendar_client import get_upcoming_events, create_event
from memory import init_db, save_message, get_last_messages
from reasoning import ask_llm

app = FastAPI()
init_db()


class MessageRequest(BaseModel):
    user_id: str
    message: str


@app.post("/message")
async def handle_message(req: MessageRequest):
    save_message(req.user_id, req.message)
    short_term_memory = get_last_messages(req.user_id, limit=10)

    # Obtener eventos existentes
    calendar_events = get_upcoming_events()
    events_text = "\n".join([f"{e['start']}: {e['summary']}" for e in calendar_events])
    short_term_memory.append(f"Próximos eventos:\n{events_text}")

    # Consultar LLM
    respuesta, action = ask_llm(req.message, short_term_memory)  # suponiendo que LLM devuelve acción

    # Si la acción indica crear un evento
    if action and action.get("action") == "create_event":
        created = create_event(
            title=action["title"],
            start_time=action["start_time"],
            end_time=action["end_time"],
            description=action.get("description", "")
        )
        respuesta += f"\n✅ Evento creado: {created.get('summary')} el {created.get('start')['dateTime']}"

    save_message(req.user_id, respuesta)
    return {"response": respuesta}
