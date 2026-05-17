from fastapi import APIRouter, UploadFile, File, Form

from app.services.ocr import extract_text, extract_pix_info

import shutil

router = APIRouter()

UPLOAD_DIR = "uploads"

@router.post("/pix/validar")
async def validar_pix(
    nome: str = Form(...),
    telefone: str = Form(...),
    valor_esperado: str = Form(...),
    comprovante: UploadFile = File(...)
):

    file_path = f"{UPLOAD_DIR}/{comprovante.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(comprovante.file, buffer)

    texto = extract_text(file_path)

    dados = extract_pix_info(texto)

    validado = False

    if dados["valor"]:

        valor_detectado = (
            dados["valor"]
            .replace(".", "")
            .replace(",", ".")
        )

        valor_esperado_formatado = (
            valor_esperado
            .replace(".", "")
            .replace(",", ".")
        )

        validado = valor_detectado == valor_esperado_formatado

    return {
        "nome": nome,
        "telefone": telefone,
        "valor_detectado": dados["valor"],
        "validado": validado,
        "texto_extraido": dados["texto_extraido"]
    }