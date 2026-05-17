from sqlalchemy import Column, String, Boolean, Integer, Text, DateTime
from sqlalchemy.sql import func

from backend.app.database.database import Base

class Contact(Base):
    __tablename__ = "contatos"

    telefone = Column(String, primary_key=True)

    etapa = Column(String, default="MENU")

    atendimento_humano = Column(Boolean, default=False)

    criado_em = Column(DateTime(timezone=True), server_default=func.now())

    atualizado_em = Column(DateTime(timezone=True), server_default=func.now())

class Message(Base):
    __tablename__ = "mensagens"

    id = Column(Integer, primary_key=True, index=True)

    telefone = Column(String)

    mensagem = Column(Text)

    direcao = Column(String)

    atendente = Column(String)

    criado_em = Column(DateTime(timezone=True), server_default=func.now())