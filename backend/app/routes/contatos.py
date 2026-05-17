from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from app.database.database import get_db

router = APIRouter(
    prefix="/contatos",
    tags=["Contatos"]
)

@router.get("/humanos")
def listar_humanos(
    db: Session = Depends(get_db)
):

    result = db.execute(text("""
        SELECT
            telefone,
            nome,
            etapa,
            ultima_interacao,
            atendimento_humano::boolean
        FROM contatos
        WHERE atendimento_humano IS TRUE
        ORDER BY ultima_interacao DESC
    """))

    contatos = [
        dict(row._mapping)
        for row in result
    ]

    return contatos