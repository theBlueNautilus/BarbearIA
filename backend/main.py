"""
BarbearIA - Sistema de Gerenciamento de Barbearia
Main Application - Configuração e inicialização do FastAPI
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from controllers import clientes_router, funcionarios_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Gerencia o ciclo de vida da aplicação"""
    # Startup
    print("✅ BarbearIA API inicializada")
    
    yield
    
    # Shutdown
    print("🔴 Aplicação encerrada")


# Criar aplicação FastAPI
app = FastAPI(
    title="BarbearIA API",
    description="API para gerenciamento de barbearia com arquitetura em camadas",
    version="1.0.0",
    lifespan=lifespan
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especificar origens permitidas
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Registrar routers
app.include_router(clientes_router, prefix="/api/clientes")
app.include_router(funcionarios_router, prefix="/api/funcionarios")


@app.get("/")
def root():
    """Endpoint raiz - informações da API"""
    return {
        "message": "BarbearIA API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "clientes": "/api/clientes/",
            "funcionarios": "/api/funcionarios/"
        }
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
