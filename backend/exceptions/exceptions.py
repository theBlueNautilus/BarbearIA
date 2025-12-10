"""
Exceções customizadas do sistema
"""


class BarbearIAException(Exception):
    """Exceção base do sistema"""
    pass


class RepositoryException(BarbearIAException):
    """Exceções da camada de repositório (erros de BD)"""
    pass


class DatabaseConnectionError(RepositoryException):
    """Erro ao conectar com o banco de dados"""
    pass


class RecordNotFoundError(RepositoryException):
    """Registro não encontrado no banco de dados"""
    pass


class ServiceException(BarbearIAException):
    """Exceções da camada de serviço (regras de negócio)"""
    pass


class EmailAlreadyExistsError(ServiceException):
    """Email já cadastrado no sistema"""
    pass


class ValidationError(BarbearIAException):
    """Erro de validação de dados"""
    pass
