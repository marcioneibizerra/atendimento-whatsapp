from pydantic import BaseModel


class TelefoneRequest(BaseModel):
    telefone: str


class MensagemRequest(BaseModel):
    telefone: str
    mensagem: str