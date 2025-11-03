"""
Módulo de conexión a la base de datos SQLite
Gestiona la conexión y operaciones básicas con la BD
"""
import sqlite3
from contextlib import contextmanager
import os

class Database:
    """Clase para gestionar la conexión con SQLite"""
    
    def __init__(self, db_name="motoshop.db"):
        """Inicializa la conexión a la base de datos"""
        self.db_path = os.path.join(os.path.dirname(__file__), db_name)
        self.connection = None
    
    def connect(self):
        """Establece conexión con la base de datos"""
        try:
            self.connection = sqlite3.connect(self.db_path, check_same_thread=False)
            self.connection.row_factory = sqlite3.Row  # Permite acceso por nombre de columna
            return self.connection
        except sqlite3.Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            return None
    
    def close(self):
        """Cierra la conexión con la base de datos"""
        if self.connection:
            self.connection.close()
    
    @contextmanager
    def get_cursor(self):
        """Context manager para obtener un cursor y hacer commit/rollback automático"""
        conn = self.connect()
        cursor = conn.cursor()
        try:
            yield cursor
            conn.commit()
        except Exception as e:
            conn.rollback()
            print(f"Error en transacción: {e}")
            raise
        finally:
            cursor.close()
            self.close()
    
    def execute_query(self, query, params=None):
        """
        Ejecuta una consulta SQL (INSERT, UPDATE, DELETE)
        Retorna el ID del último registro insertado
        """
        try:
            with self.get_cursor() as cursor:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                return cursor.lastrowid
        except sqlite3.Error as e:
            print(f"Error ejecutando query: {e}")
            return None
    
    def fetch_one(self, query, params=None):
        """
        Ejecuta una consulta SELECT y retorna un solo resultado
        """
        try:
            with self.get_cursor() as cursor:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                result = cursor.fetchone()
                return dict(result) if result else None
        except sqlite3.Error as e:
            print(f"Error en fetch_one: {e}")
            return None
    
    def fetch_all(self, query, params=None):
        """
        Ejecuta una consulta SELECT y retorna todos los resultados
        """
        try:
            with self.get_cursor() as cursor:
                if params:
                    cursor.execute(query, params)
                else:
                    cursor.execute(query)
                results = cursor.fetchall()
                return [dict(row) for row in results] if results else []
        except sqlite3.Error as e:
            print(f"Error en fetch_all: {e}")
            return []

# Instancia global de la base de datos
db = Database()