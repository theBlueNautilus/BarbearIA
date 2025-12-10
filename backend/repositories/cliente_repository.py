"""
Camada Repository - Persistência de Clientes
Responsabilidade: Operações CRUD no banco de dados usando PyMySQL
"""
import pymysql
from typing import List, Optional
from models import Cliente
from config import DBConnection
from exceptions import RepositoryException, RecordNotFoundError


class ClienteRepository:
    """Repositório para gerenciar persistência de Clientes"""
    
    def __init__(self):
        self.db = DBConnection()
    
    def criar(self, cliente: Cliente) -> Cliente:
        """
        Cria um novo cliente no banco de dados
        
        Args:
            cliente: Objeto Cliente a ser criado
            
        Returns:
            Cliente com ID preenchido
            
        Raises:
            RepositoryException: Se ocorrer erro ao criar o cliente
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    INSERT INTO clientes 
                    (nome, email, senha_hash, telefone, foto_url, ativo)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """
                    cursor.execute(sql, (
                        cliente.nome,
                        cliente.email,
                        cliente.senha_hash,
                        cliente.telefone,
                        cliente.foto_url,
                        cliente.ativo
                    ))
                    conn.commit()
                    cliente.id = cursor.lastrowid
                    return cliente
        except pymysql.IntegrityError as e:
            if 'Duplicate entry' in str(e) and 'email' in str(e):
                raise RepositoryException(f"Email já cadastrado: {cliente.email}")
            raise RepositoryException(f"Erro de integridade ao criar cliente: {str(e)}")
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao criar cliente: {str(e)}")
    
    def buscar_por_id(self, cliente_id: int) -> Optional[Cliente]:
        """
        Busca um cliente por ID
        
        Args:
            cliente_id: ID do cliente
            
        Returns:
            Cliente encontrado ou None
            
        Raises:
            RepositoryException: Se ocorrer erro na busca
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    SELECT id, nome, email, senha_hash, telefone, foto_url, ativo
                    FROM clientes
                    WHERE id = %s
                    """
                    cursor.execute(sql, (cliente_id,))
                    row = cursor.fetchone()
                    
                    if row:
                        return Cliente(
                            id=row['id'],
                            nome=row['nome'],
                            email=row['email'],
                            senha_hash=row['senha_hash'],
                            telefone=row['telefone'],
                            foto_url=row['foto_url'],
                            ativo=bool(row['ativo'])
                        )
                    return None
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao buscar cliente: {str(e)}")
    
    def buscar_por_email(self, email: str) -> Optional[Cliente]:
        """
        Busca um cliente por email
        
        Args:
            email: Email do cliente
            
        Returns:
            Cliente encontrado ou None
            
        Raises:
            RepositoryException: Se ocorrer erro na busca
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    SELECT id, nome, email, senha_hash, telefone, foto_url, ativo
                    FROM clientes
                    WHERE email = %s
                        AND ativo = 1
                    """
                    cursor.execute(sql, (email,))
                    row = cursor.fetchone()
                    
                    if row:
                        return Cliente(
                            id=row['id'],
                            nome=row['nome'],
                            email=row['email'],
                            senha_hash=row['senha_hash'],
                            telefone=row['telefone'],
                            foto_url=row['foto_url'],
                            ativo=bool(row['ativo'])
                        )
                    return None
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao buscar cliente por email: {str(e)}")
    
    def listar_todos(self, apenas_ativos: bool = False) -> List[Cliente]:
        """
        Lista todos os clientes
        
        Args:
            apenas_ativos: Se True, retorna apenas clientes ativos
            
        Returns:
            Lista de clientes
            
        Raises:
            RepositoryException: Se ocorrer erro na listagem
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    if apenas_ativos:
                        sql = """
                        SELECT id, nome, email, senha_hash, telefone, foto_url, ativo
                        FROM clientes
                        WHERE ativo = 1
                        ORDER BY nome
                        """
                    else:
                        sql = """
                        SELECT id, nome, email, senha_hash, telefone, foto_url, ativo
                        FROM clientes
                        ORDER BY nome
                        """
                    
                    cursor.execute(sql)
                    rows = cursor.fetchall()
                    
                    clientes = []
                    for row in rows:
                        cliente = Cliente(
                            id=row['id'],
                            nome=row['nome'],
                            email=row['email'],
                            senha_hash=row['senha_hash'],
                            telefone=row['telefone'],
                            foto_url=row['foto_url'],
                            ativo=bool(row['ativo'])
                        )
                        clientes.append(cliente)
                    
                    return clientes
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao listar clientes: {str(e)}")
    
    def atualizar(self, cliente: Cliente) -> Cliente:
        """
        Atualiza um cliente existente
        
        Args:
            cliente: Cliente com dados atualizados
            
        Returns:
            Cliente atualizado
            
        Raises:
            RecordNotFoundError: Se cliente não existe
            RepositoryException: Se ocorrer erro na atualização
        """
        if not cliente.id:
            raise ValueError("Cliente deve ter ID para ser atualizado")
        
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = """
                    UPDATE clientes
                    SET nome = %s, email = %s, senha_hash = %s, 
                        telefone = %s, foto_url = %s, ativo = %s
                    WHERE id = %s
                    """
                    result = cursor.execute(sql, (
                        cliente.nome,
                        cliente.email,
                        cliente.senha_hash,
                        cliente.telefone,
                        cliente.foto_url,
                        cliente.ativo,
                        cliente.id
                    ))
                    
                    if result == 0:
                        raise RecordNotFoundError(f"Cliente com ID {cliente.id} não encontrado")
                    
                    conn.commit()
                    return cliente
        except pymysql.IntegrityError as e:
            if 'Duplicate entry' in str(e) and 'email' in str(e):
                raise RepositoryException(f"Email já cadastrado: {cliente.email}")
            raise RepositoryException(f"Erro de integridade ao atualizar cliente: {str(e)}")
        except RecordNotFoundError:
            raise
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao atualizar cliente: {str(e)}")
    
    def deletar(self, cliente_id: int) -> bool:
        """
        Deleta um cliente (soft delete - marca como inativo)
        
        Args:
            cliente_id: ID do cliente a ser deletado
            
        Returns:
            True se deletado com sucesso
            
        Raises:
            RecordNotFoundError: Se cliente não existe
            RepositoryException: Se ocorrer erro na deleção
        """
        conn = self.db.get_connection()
        try:
            with conn:
                with conn.cursor() as cursor:
                    sql = "UPDATE clientes SET ativo = 0 WHERE id = %s"
                    result = cursor.execute(sql, (cliente_id,))
                    
                    if result == 0:
                        raise RecordNotFoundError(f"Cliente com ID {cliente_id} não encontrado")
                    
                    conn.commit()
                    return True
        except RecordNotFoundError:
            raise
        except pymysql.Error as e:
            raise RepositoryException(f"Erro ao deletar cliente: {str(e)}")
