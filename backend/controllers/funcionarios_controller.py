"""
API Layer - Endpoints para Funcionários
Responsabilidade: Validação de entrada HTTP e exposição de endpoints
"""
from typing import List, Optional
from fastapi import APIRouter, HTTPException, status
from services import FuncionarioService
from exceptions import (
    EmailAlreadyExistsError,
    RecordNotFoundError,
    RepositoryException,
    ServiceException
)


router = APIRouter(tags=["Funcionarios"])
service = FuncionarioService()


# Schemas (classes simples para validação de entrada/saída)
class FuncionarioCreate:
    """Schema para criação de funcionário"""
    def __init__(
        self,
        nome: str,
        email: str,
        senha: str,
        barbeiro: bool = False,
        admin: bool = False,
        foto_url: Optional[str] = None
    ):
        # Validações de API: campos obrigatórios e formato básico
        if not nome or not isinstance(nome, str) or len(nome.strip()) == 0:
            raise ValueError("Nome é obrigatório e deve ser uma string não vazia")
        if not email or not isinstance(email, str) or len(email.strip()) == 0:
            raise ValueError("Email é obrigatório e deve ser uma string não vazia")
        if not senha or not isinstance(senha, str) or len(senha) < 6:
            raise ValueError("Senha é obrigatória e deve ter pelo menos 6 caracteres")
        if not isinstance(barbeiro, bool):
            raise ValueError("Barbeiro deve ser um booleano")
        if not isinstance(admin, bool):
            raise ValueError("Admin deve ser um booleano")
        
        self.nome = nome.strip()
        self.email = email.strip()
        self.senha = senha
        self.barbeiro = barbeiro
        self.admin = admin
        self.foto_url = foto_url.strip() if foto_url else None


class FuncionarioUpdate:
    """Schema para atualização de funcionário"""
    def __init__(
        self,
        nome: Optional[str] = None,
        email: Optional[str] = None,
        senha: Optional[str] = None,
        barbeiro: Optional[bool] = None,
        admin: Optional[bool] = None,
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
        if barbeiro is not None and not isinstance(barbeiro, bool):
            raise ValueError("Barbeiro deve ser um booleano")
        if admin is not None and not isinstance(admin, bool):
            raise ValueError("Admin deve ser um booleano")
        if ativo is not None and not isinstance(ativo, bool):
            raise ValueError("Ativo deve ser um booleano")
        
        self.nome = nome.strip() if nome else None
        self.email = email.strip() if email else None
        self.senha = senha
        self.barbeiro = barbeiro
        self.admin = admin
        self.foto_url = foto_url.strip() if foto_url else None
        self.ativo = ativo


class FuncionarioResponse:
    """Schema para resposta de funcionário (sem senha)"""
    def __init__(self, funcionario):
        self.id = funcionario.id
        self.nome = funcionario.nome
        self.email = funcionario.email
        self.barbeiro = funcionario.barbeiro
        self.admin = funcionario.admin
        self.foto_url = funcionario.foto_url
        self.ativo = funcionario.ativo
    
    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "barbeiro": self.barbeiro,
            "admin": self.admin,
            "foto_url": self.foto_url,
            "ativo": self.ativo
        }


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
