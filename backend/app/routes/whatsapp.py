from fastapi import APIRouter, Request
from sqlalchemy.orm import Session

from app.database.database import SessionLocal
from app.models.models import Contact
from app.services.waha import send_text

router = APIRouter()

@router.post("/webhook/whatsapp")
async def whatsapp_webhook(request: Request):

    body = await request.json()

    payload = body.get("body", {}).get("payload", {})

    telefone = payload.get("from")
    mensagem = payload.get("body")

    db: Session = SessionLocal()

    contato = db.query(Contact).filter(
        Contact.telefone == telefone
    ).first()

    if not contato:

        contato = Contact(
            telefone=telefone,
            etapa="MENU",
            atendimento_humano=False
        )

        db.add(contato)
        db.commit()

    if contato.atendimento_humano:
        return {
            "status": "human_service_active"
        }

    if mensagem == "1":

        send_text(
            telefone,
            "Nosso comercial irá atendê-lo em breve."
        )

    elif mensagem == "2":

        send_text(
            telefone,
            "Nosso financeiro irá atendê-lo em breve."
        )

    elif mensagem == "4":

        contato.atendimento_humano = True
        contato.etapa = "HUMANO"

        db.commit()

        send_text(
            telefone,
            "Seu atendimento foi transferido para um atendente."
        )

    else:

        send_text(
            telefone,
            "Olá 👋\n\n"
            "1️⃣ Comercial\n"
            "2️⃣ Financeiro\n"
            "4️⃣ Atendimento Humano"
        )

    return {
        "success": True
    }