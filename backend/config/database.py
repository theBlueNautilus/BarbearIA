"""
Database Connection - Gerenciador de conexões com MySQL usando PyMySQL
"""
import pymysql
import os


class DBConnection:
    """Classe para gerenciar conexões com o banco de dados"""
    
    def __init__(self):
        self.host = os.getenv("MYSQL_HOST", "localhost")
        self.port = int(os.getenv("MYSQL_PORT", "3306"))
        self.user = os.getenv("MYSQL_USER", "barbearia_user")
        self.password = os.getenv("MYSQL_PASSWORD", "")
        self.database = os.getenv("MYSQL_DATABASE", "barbearia_db")
    
    def get_connection(self):
        """Cria e retorna uma nova conexão com o banco de dados"""
        return pymysql.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
            database=self.database,
            cursorclass=pymysql.cursors.DictCursor
        )
