"""
Camada Model/Domain - Entidade Funcionario
Herda de Usuario e adiciona validações específicas
"""
from typing import Optional
from .usuario import Usuario


class Funcionario(Usuario):
    """Classe Funcionario - herda de Usuario"""
    
    def __init__(
        self,
        nome: str,
        email: str,
        senha_hash: str,
        barbeiro: bool = False,
        admin: bool = False,
        id: Optional[int] = None,
        foto_url: Optional[str] = None,
        ativo: bool = True
    ):
        # Inicializa atributos específicos de Funcionario primeiro
        self.barbeiro = barbeiro
        self.admin = admin
        
        # Chama o construtor da classe pai
        super().__init__(nome, email, senha_hash, id, foto_url, ativo)
    
    def _validar(self):
        """Valida integridade do Funcionario (sobrescreve método do pai)"""
        # Primeiro valida as regras de Usuario
        super()._validar()
        
        # Depois valida regras específicas de Funcionario
        if not isinstance(self.barbeiro, bool):
            raise ValueError("Barbeiro deve ser um booleano")
        
        if not isinstance(self.admin, bool):
            raise ValueError("Admin deve ser um booleano")
    
    def to_dict(self) -> dict:
        """Converte Funcionario para dicionário"""
        dados = super().to_dict()
        dados['barbeiro'] = self.barbeiro
        dados['admin'] = self.admin
        return dados
    
    def __repr__(self):
        return f"<Funcionario(id={self.id}, nome='{self.nome}', barbeiro={self.barbeiro}, admin={self.admin})>"
