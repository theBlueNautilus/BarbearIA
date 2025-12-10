"""
DTOs para Funcionários
Schemas para validação de entrada/saída da API
"""
from typing import Optional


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
