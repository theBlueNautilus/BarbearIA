"""
Camada Service - Lógica de negócio para Funcionários
Responsabilidade: Regras de negócio e orquestração
"""
import hashlib
from typing import List, Optional
from models import Funcionario
from repositories import FuncionarioRepository
from exceptions import ServiceException, EmailAlreadyExistsError, RecordNotFoundError


class FuncionarioService:
    """Serviço para gerenciar lógica de negócio de Funcionários"""
    
    def __init__(self):
        self.repository = FuncionarioRepository()
    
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
    
    def criar_funcionario(
        self,
        nome: str,
        email: str,
        senha: str,
        barbeiro: bool = False,
        admin: bool = False,
        foto_url: Optional[str] = None
    ) -> Funcionario:
        """
        Cria um novo funcionário
        
        Regras de negócio:
        - Email deve ser único no sistema
        - Senha deve ser hashada antes de salvar
        - Admin deve ser também barbeiro (validado no model)
        
        Args:
            nome: Nome do funcionário
            email: Email do funcionário
            senha: Senha em texto plano
            barbeiro: Se é barbeiro
            admin: Se é admin
            foto_url: URL da foto (opcional)
            
        Returns:
            Funcionario criado
            
        Raises:
            EmailAlreadyExistsError: Se email já existe
            ServiceException: Se ocorrer erro na criação
        """
        # Regra de negócio: verificar se email já existe
        funcionario_existente = self.repository.buscar_por_email(email)
        if funcionario_existente:
            raise EmailAlreadyExistsError(f"Email já cadastrado: {email}")
        
        # Regra de negócio: hashear senha
        senha_hash = self.hash_senha(senha)
        
        # Criar objeto Funcionario (validações de integridade são feitas no model)
        funcionario = Funcionario(
            nome=nome,
            email=email,
            senha_hash=senha_hash,
            barbeiro=barbeiro,
            admin=admin,
            foto_url=foto_url,
            ativo=True
        )
        
        # Persistir no banco
        return self.repository.criar(funcionario)
    
    def buscar_funcionario(self, funcionario_id: int) -> Funcionario:
        """
        Busca um funcionário por ID
        
        Args:
            funcionario_id: ID do funcionário
            
        Returns:
            Funcionario encontrado
            
        Raises:
            RecordNotFoundError: Se funcionário não existe
        """
        funcionario = self.repository.buscar_por_id(funcionario_id)
        if not funcionario:
            raise RecordNotFoundError(f"Funcionário com ID {funcionario_id} não encontrado")
        return funcionario
    
    def listar_funcionarios(
        self,
        apenas_ativos: bool = False,
        apenas_barbeiros: bool = False
    ) -> List[Funcionario]:
        """
        Lista todos os funcionários
        
        Args:
            apenas_ativos: Se True, retorna apenas funcionários ativos
            apenas_barbeiros: Se True, retorna apenas barbeiros
            
        Returns:
            Lista de funcionários
        """
        return self.repository.listar_todos(
            apenas_ativos=apenas_ativos,
            apenas_barbeiros=apenas_barbeiros
        )
    
    def atualizar_funcionario(
        self,
        funcionario_id: int,
        nome: Optional[str] = None,
        email: Optional[str] = None,
        senha: Optional[str] = None,
        barbeiro: Optional[bool] = None,
        admin: Optional[bool] = None,
        foto_url: Optional[str] = None,
        ativo: Optional[bool] = None
    ) -> Funcionario:
        """
        Atualiza dados de um funcionário
        
        Regras de negócio:
        - Se email for alterado, verificar se novo email já existe
        - Se senha for alterada, hashear nova senha
        - Admin deve ser também barbeiro (validado no model)
        
        Args:
            funcionario_id: ID do funcionário
            nome: Novo nome (opcional)
            email: Novo email (opcional)
            senha: Nova senha (opcional)
            barbeiro: Novo status barbeiro (opcional)
            admin: Novo status admin (opcional)
            foto_url: Nova URL da foto (opcional)
            ativo: Novo status (opcional)
            
        Returns:
            Funcionario atualizado
            
        Raises:
            RecordNotFoundError: Se funcionário não existe
            EmailAlreadyExistsError: Se novo email já existe
        """
        # Buscar funcionário existente
        funcionario = self.buscar_funcionario(funcionario_id)
        
        # Atualizar apenas campos fornecidos
        if nome is not None:
            funcionario.nome = nome
        
        if email is not None and email != funcionario.email:
            # Regra de negócio: verificar se novo email já existe
            func_com_email = self.repository.buscar_por_email(email)
            if func_com_email and func_com_email.id != funcionario_id:
                raise EmailAlreadyExistsError(f"Email já cadastrado: {email}")
            funcionario.email = email
        
        if senha is not None:
            # Regra de negócio: hashear nova senha
            funcionario.senha_hash = self.hash_senha(senha)
        
        if barbeiro is not None:
            funcionario.barbeiro = barbeiro
        
        if admin is not None:
            funcionario.admin = admin
        
        if foto_url is not None:
            funcionario.foto_url = foto_url
        
        if ativo is not None:
            funcionario.ativo = ativo
        
        # Validações de integridade são feitas no model ao recriar o objeto
        funcionario_atualizado = Funcionario(
            id=funcionario.id,
            nome=funcionario.nome,
            email=funcionario.email,
            senha_hash=funcionario.senha_hash,
            barbeiro=funcionario.barbeiro,
            admin=funcionario.admin,
            foto_url=funcionario.foto_url,
            ativo=funcionario.ativo
        )
        
        return self.repository.atualizar(funcionario_atualizado)
    
    def deletar_funcionario(self, funcionario_id: int) -> bool:
        """
        Deleta um funcionário (soft delete)
        
        Args:
            funcionario_id: ID do funcionário
            
        Returns:
            True se deletado com sucesso
            
        Raises:
            RecordNotFoundError: Se funcionário não existe
        """
        return self.repository.deletar(funcionario_id)
    
    def verificar_senha(self, funcionario_id: int, senha: str) -> bool:
        """
        Verifica se a senha está correta
        
        Args:
            funcionario_id: ID do funcionário
            senha: Senha em texto plano
            
        Returns:
            True se senha correta, False caso contrário
        """
        funcionario = self.buscar_funcionario(funcionario_id)
        senha_hash = self.hash_senha(senha)
        return funcionario.senha_hash == senha_hash
