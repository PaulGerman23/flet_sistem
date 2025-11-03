"""
Modelo de Usuario
Gestiona las operaciones CRUD de usuarios
"""
from database.connection import db
import hashlib

class UsuarioModel:
    """Modelo para gestionar usuarios del sistema"""
    
    @staticmethod
    def authenticate(username, password):
        """
        Autentica un usuario con username y password
        Retorna el usuario si las credenciales son válidas, None en caso contrario
        """
        # Hash de la contraseña
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        query = """
        SELECT u.*, r.tipo as rol_tipo 
        FROM usuarios u
        INNER JOIN rol_usuarios r ON u.rol_id = r.id
        WHERE u.username = ? AND u.password = ? AND u.status = 1
        """
        
        result = db.fetch_one(query, (username, hashed_password))
        return result
    
    @staticmethod
    def get_by_id(user_id):
        """Obtiene un usuario por su ID"""
        query = """
        SELECT u.*, r.tipo as rol_tipo 
        FROM usuarios u
        INNER JOIN rol_usuarios r ON u.rol_id = r.id
        WHERE u.id = ?
        """
        return db.fetch_one(query, (user_id,))
    
    @staticmethod
    def get_all():
        """Obtiene todos los usuarios activos"""
        query = """
        SELECT u.*, r.tipo as rol_tipo 
        FROM usuarios u
        INNER JOIN rol_usuarios r ON u.rol_id = r.id
        WHERE u.status = 1
        ORDER BY u.name, u.lastname
        """
        return db.fetch_all(query)
    
    @staticmethod
    def create(name, lastname, dni, username, password, email, phone, address, rol_id):
        """Crea un nuevo usuario"""
        # Hash de la contraseña
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        query = """
        INSERT INTO usuarios 
        (name, lastname, dni, username, password, email, phone, address, rol_id, status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
        """
        
        params = (name, lastname, dni, username, hashed_password, email, phone, address, rol_id)
        return db.execute_query(query, params)
    
    @staticmethod
    def update(user_id, name, lastname, dni, email, phone, address, rol_id):
        """Actualiza un usuario existente"""
        query = """
        UPDATE usuarios 
        SET name = ?, lastname = ?, dni = ?, email = ?, phone = ?, address = ?, rol_id = ?
        WHERE id = ?
        """
        
        params = (name, lastname, dni, email, phone, address, rol_id, user_id)
        return db.execute_query(query, params)
    
    @staticmethod
    def update_password(user_id, new_password):
        """Actualiza la contraseña de un usuario"""
        hashed_password = hashlib.sha256(new_password.encode()).hexdigest()
        
        query = "UPDATE usuarios SET password = ? WHERE id = ?"
        return db.execute_query(query, (hashed_password, user_id))
    
    @staticmethod
    def delete(user_id):
        """Desactiva un usuario (soft delete)"""
        query = "UPDATE usuarios SET status = 0 WHERE id = ?"
        return db.execute_query(query, (user_id,))
    
    @staticmethod
    def get_roles():
        """Obtiene todos los roles disponibles"""
        query = "SELECT * FROM rol_usuarios ORDER BY id"
        return db.fetch_all(query)