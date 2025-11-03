"""
Controlador de Usuario
Lógica de negocio para la gestión de usuarios
"""
from models.usuario_model import UsuarioModel

class UsuarioController:
    """Controlador para gestionar la lógica de usuarios"""
    
    @staticmethod
    def login(username, password):
        """
        Valida las credenciales del usuario
        Retorna: (success: bool, message: str, user: dict|None)
        """
        if not username or not password:
            return False, "Usuario y contraseña son requeridos", None
        
        user = UsuarioModel.authenticate(username, password)
        
        if user:
            return True, "Login exitoso", user
        else:
            return False, "Usuario o contraseña incorrectos", None
    
    @staticmethod
    def get_user_by_id(user_id):
        """Obtiene un usuario por ID"""
        user = UsuarioModel.get_by_id(user_id)
        if user:
            return True, "Usuario encontrado", user
        return False, "Usuario no encontrado", None
    
    @staticmethod
    def get_all_users():
        """Obtiene todos los usuarios"""
        users = UsuarioModel.get_all()
        return True, f"{len(users)} usuarios encontrados", users
    
    @staticmethod
    def create_user(name, lastname, dni, username, password, email, phone, address, rol_id):
        """Crea un nuevo usuario con validaciones"""
        # Validaciones
        if not all([name, lastname, dni, username, password, email]):
            return False, "Todos los campos obligatorios deben completarse", None
        
        if len(password) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres", None
        
        try:
            user_id = UsuarioModel.create(
                name, lastname, dni, username, password, 
                email, phone, address, rol_id
            )
            
            if user_id:
                return True, "Usuario creado exitosamente", user_id
            else:
                return False, "Error al crear usuario", None
        except Exception as e:
            return False, f"Error: {str(e)}", None
    
    @staticmethod
    def update_user(user_id, name, lastname, dni, email, phone, address, rol_id):
        """Actualiza un usuario existente"""
        if not all([name, lastname, dni, email]):
            return False, "Los campos obligatorios no pueden estar vacíos", None
        
        try:
            result = UsuarioModel.update(user_id, name, lastname, dni, email, phone, address, rol_id)
            if result is not None:
                return True, "Usuario actualizado exitosamente", result
            return False, "Error al actualizar usuario", None
        except Exception as e:
            return False, f"Error: {str(e)}", None
    
    @staticmethod
    def delete_user(user_id):
        """Desactiva un usuario"""
        try:
            result = UsuarioModel.delete(user_id)
            if result is not None:
                return True, "Usuario desactivado exitosamente", result
            return False, "Error al desactivar usuario", None
        except Exception as e:
            return False, f"Error: {str(e)}", None
    
    @staticmethod
    def change_password(user_id, new_password):
        """Cambia la contraseña de un usuario"""
        if len(new_password) < 6:
            return False, "La contraseña debe tener al menos 6 caracteres", None
        
        try:
            result = UsuarioModel.update_password(user_id, new_password)
            if result is not None:
                return True, "Contraseña actualizada exitosamente", result
            return False, "Error al actualizar contraseña", None
        except Exception as e:
            return False, f"Error: {str(e)}", None
    
    @staticmethod
    def get_roles():
        """Obtiene todos los roles disponibles"""
        roles = UsuarioModel.get_roles()
        return True, f"{len(roles)} roles encontrados", roles