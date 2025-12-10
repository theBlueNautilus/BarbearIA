"""
API Layer - Endpoints para Clientes
Responsabilidade: Validação de entrada HTTP e exposição de endpoints
"""
from fastapi import APIRouter, HTTPException, status
from services import ClienteService
from dto import ClienteCreate, ClienteUpdate, ClienteResponse
from exceptions import (
    EmailAlreadyExistsError,
    RecordNotFoundError,
    RepositoryException,
    ServiceException
)


router = APIRouter(tags=["Clientes"])
service = ClienteService()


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
