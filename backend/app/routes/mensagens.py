from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.database import get_db

from app.schemas import MensagemRequest

from app.services.waha import enviar_mensagem

router = APIRouter(
    prefix="/mensagens",
    tags=["Mensagens"]
)


@router.get("/{telefone}")
def listar_mensagens(
    telefone: str,
    db: Session = Depends(get_db)
):

    result = db.execute(text("""
        SELECT
            id,
            telefone,
            mensagem,
            direcao,
            atendente,
            criado_em
        FROM mensagens
        WHERE telefone = :telefone
        ORDER BY criado_em ASC, id ASC
    """), {
        "telefone": telefone
    })

    rows = result.fetchall()

    return [
        {
            "id": item[0],
            "telefone": item[1],
            "mensagem": item[2],
            "direcao": item[3],
            "atendente": item[4],
            "criado_em": str(item[5])
        }
        for item in rows
    ]


@router.post("/enviar")
def enviar(
    payload: MensagemRequest,
    db: Session = Depends(get_db)
):

    response = enviar_mensagem(
        payload.telefone,
        payload.mensagem
    )

    if response.get("success") is False:

        raise HTTPException(
            status_code=500,
            detail=response.get(
                "error",
                "Erro ao enviar mensagem"
            )
        )

    db.execute(text("""
        INSERT INTO mensagens (
            telefone,
            mensagem,
            tipo,
            direcao,
            atendente
        )
        VALUES (
            :telefone,
            :mensagem,
            'texto',
            'saida',
            'painel'
        )
    """), {
        "telefone": payload.telefone,
        "mensagem": payload.mensagem
    })

    db.execute(text("""
        UPDATE contatos
        SET
            ultima_interacao = NOW()
        WHERE telefone = :telefone
    """), {
        "telefone": payload.telefone
    })

    db.commit()

    return {
        "success": True,
        "message": "Mensagem enviada",
        "response": response
    }