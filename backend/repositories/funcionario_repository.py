"""
Camada Repository - Persistência de Funcionários
Responsabilidade: Operações CRUD no banco de dados usando PyMySQL
"""
import pymysql
from typing import List, Optional
from models import Funcionario
from config import DBConnection
from exceptions import RepositoryException, RecordNotFoundError


class FuncionarioRepository:
    """Repositório para gerenciar persistência de Funcionários"""
    
    def __init__(self):
        self.db = DBConnection()
    
    def criar(self, funcionario: Funcionario) -> Funcionario:
        """
        Cria um novo funcionário no banco de dados
        
        Args:
            funcionario: Objeto Funcionario a ser criado
            
        Returns:
            Funcionario com ID preenchido
            
        Raises:
            RepositoryException: Se ocorrer erro ao criar o funcionário
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    INSERT INTO funcionarios 
                    (nome, email, senha_hash, barbeiro, admin, foto_url, ativo)
                    VALUES (%s, %s, %s, %s, %s, %s, %s)
                    """
                    cursor.execute(sql, (
                        funcionario.nome,
                        funcionario.email,
                        funcionario.senha_hash,
                        funcionario.barbeiro,
                        funcionario.admin,
                        funcionario.foto_url,
                        funcionario.ativo
                    ))
                    conn.commit()
                    funcionario.id = cursor.lastrowid
                    return funcionario
        except pymysql.IntegrityError as e:
            if 'Duplicate entry' in str(e) and 'email' in str(e):
                raise RepositoryException(f"Email já cadastrado: {funcionario.email}")
            raise RepositoryException(f"Erro de integridade ao criar funcionário: {str(e)}")
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao criar funcionário: {str(e)}")
    
    def buscar_por_id(self, funcionario_id: int) -> Optional[Funcionario]:
        """
        Busca um funcionário por ID
        
        Args:
            funcionario_id: ID do funcionário
            
        Returns:
            Funcionario encontrado ou None
            
        Raises:
            RepositoryException: Se ocorrer erro na busca
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    SELECT id, nome, email, senha_hash, barbeiro, admin, foto_url, ativo
                    FROM funcionarios
                    WHERE id = %s
                    """
                    cursor.execute(sql, (funcionario_id,))
                    row = cursor.fetchone()
                    
                    if row:
                        return Funcionario(
                            id=row['id'],
                            nome=row['nome'],
                            email=row['email'],
                            senha_hash=row['senha_hash'],
                            barbeiro=bool(row['barbeiro']),
                            admin=bool(row['admin']),
                            foto_url=row['foto_url'],
                            ativo=bool(row['ativo'])
                        )
                    return None
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao buscar funcionário: {str(e)}")
    
    def buscar_por_email(self, email: str) -> Optional[Funcionario]:
        """
        Busca um funcionário por email
        
        Args:
            email: Email do funcionário
            
        Returns:
            Funcionario encontrado ou None
            
        Raises:
            RepositoryException: Se ocorrer erro na busca
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    SELECT id, nome, email, senha_hash, barbeiro, admin, foto_url, ativo
                    FROM funcionarios
                    WHERE email = %s
                        AND ativo = 1
                    """
                    cursor.execute(sql, (email,))
                    row = cursor.fetchone()
                    
                    if row:
                        return Funcionario(
                            id=row['id'],
                            nome=row['nome'],
                            email=row['email'],
                            senha_hash=row['senha_hash'],
                            barbeiro=bool(row['barbeiro']),
                            admin=bool(row['admin']),
                            foto_url=row['foto_url'],
                            ativo=bool(row['ativo'])
                        )
                    return None
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao buscar funcionário por email: {str(e)}")
    
    def listar_todos(self, apenas_ativos: bool = False, apenas_barbeiros: bool = False) -> List[Funcionario]:
        """
        Lista todos os funcionários
        
        Args:
            apenas_ativos: Se True, retorna apenas funcionários ativos
            apenas_barbeiros: Se True, retorna apenas barbeiros
            
        Returns:
            Lista de funcionários
            
        Raises:
            RepositoryException: Se ocorrer erro na listagem
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    SELECT id, nome, email, senha_hash, barbeiro, admin, foto_url, ativo
                    FROM funcionarios
                    WHERE 1=1
                    """
                    
                    if apenas_ativos:
                        sql += " AND ativo = 1"
                    
                    if apenas_barbeiros:
                        sql += " AND barbeiro = 1"
                    
                    sql += " ORDER BY nome"
                    
                    cursor.execute(sql)
                    rows = cursor.fetchall()
                    
                    funcionarios = []
                    for row in rows:
                        funcionario = Funcionario(
                            id=row['id'],
                            nome=row['nome'],
                            email=row['email'],
                            senha_hash=row['senha_hash'],
                            barbeiro=bool(row['barbeiro']),
                            admin=bool(row['admin']),
                            foto_url=row['foto_url'],
                            ativo=bool(row['ativo'])
                        )
                        funcionarios.append(funcionario)
                    
                    return funcionarios
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao listar funcionários: {str(e)}")
    
    def atualizar(self, funcionario: Funcionario) -> Funcionario:
        """
        Atualiza um funcionário existente
        
        Args:
            funcionario: Funcionario com dados atualizados
            
        Returns:
            Funcionario atualizado
            
        Raises:
            RecordNotFoundError: Se funcionário não existe
            RepositoryException: Se ocorrer erro na atualização
        """
        if not funcionario.id:
            raise ValueError("Funcionário deve ter ID para ser atualizado")
        
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    UPDATE funcionarios
                    SET nome = %s, email = %s, senha_hash = %s,
                        barbeiro = %s, admin = %s, foto_url = %s, ativo = %s
                    WHERE id = %s
                    """
                    result = cursor.execute(sql, (
                        funcionario.nome,
                        funcionario.email,
                        funcionario.senha_hash,
                        funcionario.barbeiro,
                        funcionario.admin,
                        funcionario.foto_url,
                        funcionario.ativo,
                        funcionario.id
                    ))
                    
                    if result == 0:
                        raise RecordNotFoundError(f"Funcionário com ID {funcionario.id} não encontrado")
                    
                    conn.commit()
                    return funcionario
        except pymysql.IntegrityError as e:
            if 'Duplicate entry' in str(e) and 'email' in str(e):
                raise RepositoryException(f"Email já cadastrado: {funcionario.email}")
            raise RepositoryException(f"Erro de integridade ao atualizar funcionário: {str(e)}")
        except RecordNotFoundError:
            raise
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao atualizar funcionário: {str(e)}")
    
    def deletar(self, funcionario_id: int) -> bool:
        """
        Deleta um funcionário (soft delete - marca como inativo)
        
        Args:
            funcionario_id: ID do funcionário a ser deletado
            
        Returns:
            True se deletado com sucesso
            
        Raises:
            RecordNotFoundError: Se funcionário não existe
            RepositoryException: Se ocorrer erro na deleção
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = "UPDATE funcionarios SET ativo = 0 WHERE id = %s"
                    result = cursor.execute(sql, (funcionario_id,))
                    
                    if result == 0:
                        raise RecordNotFoundError(f"Funcionário com ID {funcionario_id} não encontrado")
                    
                    conn.commit()
                    return True
        except RecordNotFoundError:
            raise
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao deletar funcionário: {str(e)}")
