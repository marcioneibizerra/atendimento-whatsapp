from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.database import get_db
from app.schemas import TelefoneRequest

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.get("/{telefone}")
def consultar_cliente(
    telefone: str,
    db: Session = Depends(get_db)
):

    result = db.execute(text("""
        SELECT
            telefone,
            etapa,
            atendimento_humano,
            ultima_interacao
        FROM contatos
        WHERE telefone = :telefone
    """), {
        "telefone": telefone
    })

    cliente = result.fetchone()

    if not cliente:
        return {
            "success": False,
            "message": "Cliente não encontrado"
        }

    return {
        "success": True,
        "cliente": {
            "telefone": cliente[0],
            "etapa": cliente[1],
            "atendimento_humano": cliente[2],
            "ultima_interacao": str(cliente[3])
        }
    }


@router.post("/resetar")
def resetar_cliente(
    payload: TelefoneRequest,
    db: Session = Depends(get_db)
):

    db.execute(text("""
        UPDATE contatos
        SET
            etapa = 'MENU',
            atendimento_humano = false,
            ultima_interacao = NOW()
        WHERE telefone = :telefone
    """), {
        "telefone": payload.telefone
    })

    db.commit()

    return {
        "success": True,
        "message": "Cliente resetado"
    }