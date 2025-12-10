"""
Camada Service - Lógica de negócio para Clientes
Responsabilidade: Regras de negócio e orquestração
"""
import hashlib
from typing import List, Optional
from models import Cliente
from repositories import ClienteRepository
from exceptions import ServiceException, EmailAlreadyExistsError, RecordNotFoundError


class ClienteService:
    """Serviço para gerenciar lógica de negócio de Clientes"""
    
    def __init__(self):
        self.repository = ClienteRepository()
    
    @staticmethod
    def hash_senha(senha: str) -> str:
        """
        Gera hash da senha usando SHA-256
        
        Args:
            senha: Senha em texto plano
            
        Returns:
            Hash da senha
        """
        return hashlib.sha256(senha.encode()).hexdigest()
    
    def criar_cliente(
        self,
        nome: str,
        email: str,
        senha: str,
        telefone: str,
        foto_url: Optional[str] = None
    ) -> Cliente:
        """
        Cria um novo cliente
        
        Regras de negócio:
        - Email deve ser único no sistema
        - Senha deve ser hashada antes de salvar
        
        Args:
            nome: Nome do cliente
            email: Email do cliente
            senha: Senha em texto plano
            telefone: Telefone do cliente
            foto_url: URL da foto (opcional)
            
        Returns:
            Cliente criado
            
        Raises:
            EmailAlreadyExistsError: Se email já existe
            ServiceException: Se ocorrer erro na criação
        """
        # Regra de negócio: verificar se email já existe
        cliente_existente = self.repository.buscar_por_email(email)
        if cliente_existente:
            raise EmailAlreadyExistsError(f"Email já cadastrado: {email}")
        
        # Regra de negócio: hashear senha
        senha_hash = self.hash_senha(senha)
        
        # Criar objeto Cliente (validações de integridade são feitas no model)
        cliente = Cliente(
            nome=nome,
            email=email,
            senha_hash=senha_hash,
            telefone=telefone,
            foto_url=foto_url,
            ativo=True
        )
        
        # Persistir no banco
        return self.repository.criar(cliente)
    
    def buscar_cliente(self, cliente_id: int) -> Cliente:
        """
        Busca um cliente por ID
        
        Args:
            cliente_id: ID do cliente
            
        Returns:
            Cliente encontrado
            
        Raises:
            RecordNotFoundError: Se cliente não existe
        """
        cliente = self.repository.buscar_por_id(cliente_id)
        if not cliente:
            raise RecordNotFoundError(f"Cliente com ID {cliente_id} não encontrado")
        return cliente
    
    def listar_clientes(self, apenas_ativos: bool = False) -> List[Cliente]:
        """
        Lista todos os clientes
        
        Args:
            apenas_ativos: Se True, retorna apenas clientes ativos
            
        Returns:
            Lista de clientes
        """
        return self.repository.listar_todos(apenas_ativos=apenas_ativos)
    
    def atualizar_cliente(
        self,
        cliente_id: int,
        nome: Optional[str] = None,
        email: Optional[str] = None,
        senha: Optional[str] = None,
        telefone: Optional[str] = None,
        foto_url: Optional[str] = None,
        ativo: Optional[bool] = None
    ) -> Cliente:
        """
        Atualiza dados de um cliente
        
        Regras de negócio:
        - Se email for alterado, verificar se novo email já existe
        - Se senha for alterada, hashear nova senha
        
        Args:
            cliente_id: ID do cliente
            nome: Novo nome (opcional)
            email: Novo email (opcional)
            senha: Nova senha (opcional)
            telefone: Novo telefone (opcional)
            foto_url: Nova URL da foto (opcional)
            ativo: Novo status (opcional)
            
        Returns:
            Cliente atualizado
            
        Raises:
            RecordNotFoundError: Se cliente não existe
            EmailAlreadyExistsError: Se novo email já existe
        """
        # Buscar cliente existente
        cliente = self.buscar_cliente(cliente_id)
        
        # Atualizar apenas campos fornecidos
        if nome is not None:
            cliente.nome = nome
        
        if email is not None and email != cliente.email:
            # Regra de negócio: verificar se novo email já existe
            cliente_com_email = self.repository.buscar_por_email(email)
            if cliente_com_email and cliente_com_email.id != cliente_id:
                raise EmailAlreadyExistsError(f"Email já cadastrado: {email}")
            cliente.email = email
        
        if senha is not None:
            # Regra de negócio: hashear nova senha
            cliente.senha_hash = self.hash_senha(senha)
        
        if telefone is not None:
            cliente.telefone = telefone
        
        if foto_url is not None:
            cliente.foto_url = foto_url
        
        if ativo is not None:
            cliente.ativo = ativo
        
        # Validações de integridade são feitas no model ao recriar o objeto
        cliente_atualizado = Cliente(
            id=cliente.id,
            nome=cliente.nome,
            email=cliente.email,
            senha_hash=cliente.senha_hash,
            telefone=cliente.telefone,
            foto_url=cliente.foto_url,
            ativo=cliente.ativo
        )
        
        return self.repository.atualizar(cliente_atualizado)
    
    def deletar_cliente(self, cliente_id: int) -> bool:
        """
        Deleta um cliente (soft delete)
        
        Args:
            cliente_id: ID do cliente
            
        Returns:
            True se deletado com sucesso
            
        Raises:
            RecordNotFoundError: Se cliente não existe
        """
        return self.repository.deletar(cliente_id)
    
    def verificar_senha(self, cliente_id: int, senha: str) -> bool:
        """
        Verifica se a senha está correta
        
        Args:
            cliente_id: ID do cliente
            senha: Senha em texto plano
            
        Returns:
            True se senha correta, False caso contrário
        """
        cliente = self.buscar_cliente(cliente_id)
        senha_hash = self.hash_senha(senha)
        return cliente.senha_hash == senha_hash
