"""
API Layer - Endpoints para Funcionários
Responsabilidade: Validação de entrada HTTP e exposição de endpoints
"""
from fastapi import APIRouter, HTTPException, status
from services import FuncionarioService
from dto import FuncionarioCreate, FuncionarioUpdate, FuncionarioResponse
from exceptions import (
    EmailAlreadyExistsError,
    RecordNotFoundError,
    RepositoryException,
    ServiceException
)


router = APIRouter(tags=["Funcionarios"])
service = FuncionarioService()


@router.post("/", status_code=status.HTTP_201_CREATED)
def criar_funcionario(data: dict):
    """
    Cria um novo funcionário
    
    **Validações de API:**
    - Campos obrigatórios: nome, email, senha
    - Senha mínima: 6 caracteres
    - barbeiro e admin são booleanos (default: False)
    """
    try:
        # Validação de entrada (camada API)
        schema = FuncionarioCreate(
            nome=data.get('nome'),
            email=data.get('email'),
            senha=data.get('senha'),
            barbeiro=data.get('barbeiro', False),
            admin=data.get('admin', False),
            foto_url=data.get('foto_url')
        )
        
        # Chamar service
        funcionario = service.criar_funcionario(
            nome=schema.nome,
            email=schema.email,
            senha=schema.senha,
            barbeiro=schema.barbeiro,
            admin=schema.admin,
            foto_url=schema.foto_url
        )
        
        return FuncionarioResponse(funcionario).to_dict()
    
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


@router.get("/{funcionario_id}/")
def buscar_funcionario(funcionario_id: int):
    """Busca um funcionário por ID"""
    try:
        funcionario = service.buscar_funcionario(funcionario_id)
        return FuncionarioResponse(funcionario).to_dict()
    
    except RecordNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")


@router.get("/")
def listar_funcionarios(apenas_ativos: bool = False, apenas_barbeiros: bool = False):
    """
    Lista todos os funcionários
    
    **Query Parameters:**
    - apenas_ativos: Se True, retorna apenas funcionários ativos (default: False)
    - apenas_barbeiros: Se True, retorna apenas barbeiros (default: False)
    """
    try:
        funcionarios = service.listar_funcionarios(
            apenas_ativos=apenas_ativos,
            apenas_barbeiros=apenas_barbeiros
        )
        return [FuncionarioResponse(f).to_dict() for f in funcionarios]
    
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")


@router.put("/{funcionario_id}/")
def atualizar_funcionario(funcionario_id: int, data: dict):
    """
    Atualiza um funcionário existente
    
    **Campos opcionais:**
    - nome, email, senha, barbeiro, admin, foto_url, ativo
    """
    try:
        # Validação de entrada (camada API)
        schema = FuncionarioUpdate(
            nome=data.get('nome'),
            email=data.get('email'),
            senha=data.get('senha'),
            barbeiro=data.get('barbeiro'),
            admin=data.get('admin'),
            foto_url=data.get('foto_url'),
            ativo=data.get('ativo')
        )
        
        # Chamar service
        funcionario = service.atualizar_funcionario(
            funcionario_id=funcionario_id,
            nome=schema.nome,
            email=schema.email,
            senha=schema.senha,
            barbeiro=schema.barbeiro,
            admin=schema.admin,
            foto_url=schema.foto_url,
            ativo=schema.ativo
        )
        
        return FuncionarioResponse(funcionario).to_dict()
    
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


@router.delete("/{funcionario_id}/", status_code=status.HTTP_204_NO_CONTENT)
def deletar_funcionario(funcionario_id: int):
    """Deleta um funcionário (soft delete)"""
    try:
        service.deletar_funcionario(funcionario_id)
        return None
    
    except RecordNotFoundError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except RepositoryException as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Erro interno: {str(e)}")
