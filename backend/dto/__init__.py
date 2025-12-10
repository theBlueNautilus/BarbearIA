"""
DTOs (Data Transfer Objects)
Schemas para validação de entrada/saída da API
"""
from .cliente_dto import ClienteCreate, ClienteUpdate, ClienteResponse
from .funcionario_dto import FuncionarioCreate, FuncionarioUpdate, FuncionarioResponse


__all__ = [
    "ClienteCreate",
    "ClienteUpdate",
    "ClienteResponse",
    "FuncionarioCreate",
    "FuncionarioUpdate",
    "FuncionarioResponse",
]
