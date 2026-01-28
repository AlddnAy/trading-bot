import os
import psycopg2
from psycopg2 import pool
from typing import Optional


class DatabaseConfig:
    def __init__(self):

        self.host = os.getenv("DB_HOST", "localhost")
        self.port = os.getenv("DB_PORT", "5432")
        self.database = os.getenv("DB_NAME", "trading_bot")
        self.user = os.getenv("DB_USER", "postgres")
        self.password = os.getenv("DB_PASSWORD", "postgres")
    
    def get_connection_string(self) -> str:
        """Connection string döndürür"""
        return f"host={self.host} port={self.port} dbname={self.database} user={self.user} password={self.password}"

class ConnectionPool:
    _instance: Optional['ConnectionPool'] = None
    _pool: Optional[pool.ThreadedConnectionPool] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def initialize(self, config: DatabaseConfig, min_conn: int = 1, max_conn: int = 10):
        """Connection pool'u başlat"""
        if self._pool is None:
            self._pool = pool.ThreadedConnectionPool(
                min_conn,
                max_conn,
                host=config.host,
                port=config.port,
                database=config.database,
                user=config.user,
                password=config.password
            )
    
    def get_connection(self):
        """Pool'dan connection al"""
        if self._pool is None:
            raise Exception("Connection pool initialized değil! initialize() çağırın.")
        return self._pool.getconn()
    
    def return_connection(self, conn):
        """Connection'ı pool'a geri ver"""
        if self._pool:
            self._pool.putconn(conn)
    
    def close_all(self):
        """Tüm connection'ları kapat"""
        if self._pool:
            self._pool.closeall()
            self._pool = None


db_pool = ConnectionPool()