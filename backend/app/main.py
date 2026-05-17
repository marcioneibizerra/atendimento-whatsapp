from fastapi import FastAPI

from app.routes.atendimento import router as atendimento_router
from app.routes.clientes import router as clientes_router
from app.routes.mensagens import router as mensagens_router
from app.routes.pix import router as pix_router
from app.routes.auth import router as auth_router
from app.routes import contatos
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Festa Junina API",
    version="1.0.0"
)

app.include_router(atendimento_router)
app.include_router(clientes_router)
app.include_router(mensagens_router)
app.include_router(pix_router)
app.include_router(auth_router)
app.include_router(contatos.router)

app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "status": "online"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }