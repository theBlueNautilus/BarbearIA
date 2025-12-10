"""
Camada Model/Domain - Entidades do sistema
Responsabilidade: Validações de integridade do objeto
"""
import re
from typing import Optional


class Usuario:
    """Classe base para todos os usuários do sistema"""
    
    def __init__(
        self,
        nome: str,
        email: str,
        senha_hash: str,
        id: Optional[int] = None,
        foto_url: Optional[str] = None,
        ativo: bool = True
    ):
        self.id = id
        self.nome = nome
        self.email = email
        self.senha_hash = senha_hash
        self.foto_url = foto_url
        self.ativo = ativo
        
        # Validações de integridade do objeto
        self._validar()
    
    def _validar(self):
        """Valida a integridade do objeto Usuario"""
        if not self.nome or not isinstance(self.nome, str):
            raise ValueError("Nome deve ser uma string não vazia")
        
        if len(self.nome.strip()) < 3:
            raise ValueError("Nome deve ter pelo menos 3 caracteres")
        
        if not self.email or not isinstance(self.email, str):
            raise ValueError("Email deve ser uma string não vazia")
        
        if not self._validar_email(self.email):
            raise ValueError("Email inválido")
        
        if not self.senha_hash or not isinstance(self.senha_hash, str):
            raise ValueError("Senha hash deve ser uma string não vazia")
        
        if not isinstance(self.ativo, bool):
            raise ValueError("Ativo deve ser um booleano")
        
        if self.foto_url is not None and not isinstance(self.foto_url, str):
            raise ValueError("Foto URL deve ser uma string ou None")
    
    @staticmethod
    def _validar_email(email: str) -> bool:
        """Valida formato básico de email"""
        padrao = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(padrao, email) is not None
    
    def to_dict(self) -> dict:
        """Converte o objeto para dicionário"""
        return {
            'id': self.id,
            'nome': self.nome,
            'email': self.email,
            'senha_hash': self.senha_hash,
            'foto_url': self.foto_url,
            'ativo': self.ativo
        }
    
    def __repr__(self):
        return f"<Usuario(id={self.id}, nome='{self.nome}', email='{self.email}')>"
