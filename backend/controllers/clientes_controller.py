"""
API Layer - Endpoints para Clientes
Responsabilidade: Validação de entrada HTTP e exposição de endpoints
"""
from typing import List, Optional
from fastapi import APIRouter, HTTPException, status
from services import ClienteService
from exceptions import (
    EmailAlreadyExistsError,
    RecordNotFoundError,
    RepositoryException,
    ServiceException
)


router = APIRouter(tags=["Clientes"])
service = ClienteService()


# Schemas (classes simples para validação de entrada/saída)
class ClienteCreate:
    """Schema para criação de cliente"""
    def __init__(self, nome: str, email: str, senha: str, telefone: str, foto_url: Optional[str] = None):
        # Validações de API: campos obrigatórios e formato básico
        if not nome or not isinstance(nome, str) or len(nome.strip()) == 0:
            raise ValueError("Nome é obrigatório e deve ser uma string não vazia")
        if not email or not isinstance(email, str) or len(email.strip()) == 0:
            raise ValueError("Email é obrigatório e deve ser uma string não vazia")
        if not senha or not isinstance(senha, str) or len(senha) < 6:
            raise ValueError("Senha é obrigatória e deve ter pelo menos 6 caracteres")
        if not telefone or not isinstance(telefone, str) or len(telefone.strip()) == 0:
            raise ValueError("Telefone é obrigatório e deve ser uma string não vazia")
        
        self.nome = nome.strip()
        self.email = email.strip()
        self.senha = senha
        self.telefone = telefone.strip()
        self.foto_url = foto_url.strip() if foto_url else None


class ClienteUpdate:
    """Schema para atualização de cliente"""
    def __init__(
        self,
        nome: Optional[str] = None,
        email: Optional[str] = None,
        senha: Optional[str] = None,
        telefone: Optional[str] = None,
        foto_url: Optional[str] = None,
        ativo: Optional[bool] = None
    ):
        # Validações de API: se fornecido, deve ser válido
        if nome is not None and (not isinstance(nome, str) or len(nome.strip()) == 0):
            raise ValueError("Nome deve ser uma string não vazia")
        if email is not None and (not isinstance(email, str) or len(email.strip()) == 0):
            raise ValueError("Email deve ser uma string não vazia")
        if senha is not None and (not isinstance(senha, str) or len(senha) < 6):
            raise ValueError("Senha deve ter pelo menos 6 caracteres")
        if telefone is not None and (not isinstance(telefone, str) or len(telefone.strip()) == 0):
            raise ValueError("Telefone deve ser uma string não vazia")
        if ativo is not None and not isinstance(ativo, bool):
            raise ValueError("Ativo deve ser um booleano")
        
        self.nome = nome.strip() if nome else None
        self.email = email.strip() if email else None
        self.senha = senha
        self.telefone = telefone.strip() if telefone else None
        self.foto_url = foto_url.strip() if foto_url else None
        self.ativo = ativo


class ClienteResponse:
    """Schema para resposta de cliente (sem senha)"""
    def __init__(self, cliente):
        self.id = cliente.id
        self.nome = cliente.nome
        self.email = cliente.email
        self.telefone = cliente.telefone
        self.foto_url = cliente.foto_url
        self.ativo = cliente.ativo
    
    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
            "foto_url": self.foto_url,
            "ativo": self.ativo
        }


@router.post("/", status_code=status.HTTP_201_CREATED)
def criar_cliente(data: dict):
    """
    Cria um novo cliente
    
    **Validações de API:**
    - Campos obrigatórios: nome, email, senha, telefone
    - Senha mínima: 6 caracteres
    """
    try:
        # Validação de entrada (camada API)
        schema = ClienteCreate(
            nome=data.get('nome'),
            email=data.get('email'),
            senha=data.get('senha'),
            telefone=data.get('telefone'),
            foto_url=data.get('foto_url')
        )
        
        # Chamar service
        cliente = service.criar_cliente(
            nome=schema.nome,
            email=schema.email,
            senha=schema.senha,
            telefone=schema.telefone,
            foto_url=schema.foto_url
        )
        
        return ClienteResponse(cliente).to_dict()
    
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except EmailAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except ServiceException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")


@router.get("/{cliente_id}/")
def buscar_cliente(cliente_id: int):
    """Busca um cliente por ID"""
    try:
        cliente = service.buscar_cliente(cliente_id)
        return ClienteResponse(cliente).to_dict()
    
    except RecordNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")


@router.get("/")
def listar_clientes(apenas_ativos: bool = False):
    """
    Lista todos os clientes
    
    **Query Parameters:**
    - apenas_ativos: Se True, retorna apenas clientes ativos (default: False)
    """
    try:
        clientes = service.listar_clientes(apenas_ativos=apenas_ativos)
        return [ClienteResponse(c).to_dict() for c in clientes]
    
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")


@router.put("/{cliente_id}/")
def atualizar_cliente(cliente_id: int, data: dict):
    """
    Atualiza um cliente existente
    
    **Campos opcionais:**
    - nome, email, senha, telefone, foto_url, ativo
    """
    try:
        # Validação de entrada (camada API)
        schema = ClienteUpdate(
            nome=data.get('nome'),
            email=data.get('email'),
            senha=data.get('senha'),
            telefone=data.get('telefone'),
            foto_url=data.get('foto_url'),
            ativo=data.get('ativo')
        )
        
        # Chamar service
        cliente = service.atualizar_cliente(
            cliente_id=cliente_id,
            nome=schema.nome,
            email=schema.email,
            senha=schema.senha,
            telefone=schema.telefone,
            foto_url=schema.foto_url,
            ativo=schema.ativo
        )
        
        return ClienteResponse(cliente).to_dict()
    
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RecordNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except EmailAlreadyExistsError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e))
    except ServiceException as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")


@router.delete("/{cliente_id}/", status_code=status.HTTP_204_NO_CONTENT)
def deletar_cliente(cliente_id: int):
    """Deleta um cliente (soft delete)"""
    try:
        service.deletar_cliente(cliente_id)
        return None
    
    except RecordNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")
