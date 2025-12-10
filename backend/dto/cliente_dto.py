"""
DTOs para Clientes
Schemas para validação de entrada/saída da API
"""
from typing import Optional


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
