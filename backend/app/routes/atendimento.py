from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.database import get_db
from app.schemas import TelefoneRequest
from app.schemas import MensagemRequest

router = APIRouter(prefix="/humano", tags=["Atendimento Humano"])


@router.post("/iniciar")
def iniciar_atendimento(
    payload: TelefoneRequest,
    db: Session = Depends(get_db)
):

    db.execute(text("""
        UPDATE contatos
        SET
            atendimento_humano = true,
            etapa = 'HUMANO',
            ultima_interacao = NOW()
        WHERE telefone = :telefone
    """), {
        "telefone": payload.telefone
    })

    db.commit()

    return {
        "success": True,
        "message": "Atendimento humano iniciado"
    }


@router.post("/finalizar")
def finalizar_atendimento(
    payload: TelefoneRequest,
    db: Session = Depends(get_db)
):

    db.execute(text("""
        UPDATE contatos
        SET
            atendimento_humano = false,
            etapa = 'MENU',
            ultima_interacao = NOW()
        WHERE telefone = :telefone
    """), {
        "telefone": payload.telefone
    })

    db.commit()

    return {
        "success": True,
        "message": "Atendimento humano finalizado"
    }

@router.post("/enviar")
def enviar(
    payload: MensagemRequest,
    db: Session = Depends(get_db)
):

    # Enviar WhatsApp
    response = enviar_mensagem(
        payload.telefone,
        payload.mensagem
    )

    # Salvar mensagem
    db.execute(text("""
        INSERT INTO mensagens (
            telefone,
            mensagem,
            direcao,
            atendente,
            created_at
        )
        VALUES (
            :telefone,
            :mensagem,
            'saida',
            'humano',
            NOW()
        )
    """), {
        "telefone": payload.telefone,
        "mensagem": payload.mensagem
    })

    # Atualizar última interação
    db.execute(text("""
        UPDATE contatos
        SET ultima_interacao = NOW()
        WHERE telefone = :telefone
    """), {
        "telefone": payload.telefone
    })

    db.commit()

    return {
        "success": True,
        "response": response
    }