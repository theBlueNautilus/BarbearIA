"""
Camada Model/Domain - Entidade Cliente
Herda de Usuario e adiciona validações específicas
"""
import re
from typing import Optional
from .usuario import Usuario


class Cliente(Usuario):
    """Classe Cliente - herda de Usuario"""
    
    def __init__(
        self,
        nome: str,
        email: str,
        senha_hash: str,
        telefone: str,
        id: Optional[int] = None,
        foto_url: Optional[str] = None,
        ativo: bool = True
    ):
        # Inicializa atributos específicos de Cliente primeiro
        self.telefone = telefone
        
        # Chama o construtor da classe pai
        super().__init__(nome, email, senha_hash, id, foto_url, ativo)
    
    def _validar(self):
        """Valida integridade do Cliente (sobrescreve método do pai)"""
        # Primeiro valida as regras de Usuario
        super()._validar()
        
        # Depois valida regras específicas de Cliente
        if not self.telefone or not isinstance(self.telefone, str):
            raise ValueError("Telefone deve ser uma string não vazia")
        
        if not self._validar_telefone(self.telefone):
            raise ValueError("Telefone inválido (formato esperado: apenas dígitos, 10-11 caracteres)")
    
    @staticmethod
    def _validar_telefone(telefone: str) -> bool:
        """Valida formato de telefone (apenas dígitos, 10-11 caracteres)"""
        # Remove caracteres comuns de formatação
        telefone_limpo = re.sub(r'[\s\-\(\)]', '', telefone)
        # Verifica se tem apenas dígitos e tamanho adequado
        return telefone_limpo.isdigit() and len(telefone_limpo) in [10, 11]
    
    def to_dict(self) -> dict:
        """Converte Cliente para dicionário"""
        dados = super().to_dict()
        dados['telefone'] = self.telefone
        return dados
    
    def __repr__(self):
        return f"<Cliente(id={self.id}, nome='{self.nome}', telefone='{self.telefone}')>"
