from database.connection import db

# ============ CLIENTE MODEL ============
class ClienteModel:
    """Modelo para gestionar clientes"""
    
    @staticmethod
    def get_all():
        """Obtiene todos los clientes activos"""
        query = "SELECT * FROM clientes WHERE estado = 1 ORDER BY apellido, nombre"
        return db.fetch_all(query)
    
    @staticmethod
    def get_by_id(cliente_id):
        """Obtiene un cliente por ID"""
        query = "SELECT * FROM clientes WHERE id = ? AND estado = 1"
        return db.fetch_one(query, (cliente_id,))
    
    @staticmethod
    def create(nombre, apellido, codigo_cliente, telefono, email, direccion, dni, cuit, condicion_iva):
        """Crea un nuevo cliente"""
        query = """
        INSERT INTO clientes 
        (nombre, apellido, codigo_cliente, telefono, email, direccion, dni, cuit, condicion_iva, estado)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
        """
        params = (nombre, apellido, codigo_cliente, telefono, email, direccion, dni, cuit, condicion_iva)
        return db.execute_query(query, params)
    
    @staticmethod
    def get_next_codigo():
        """Obtiene el siguiente código de cliente"""
        query = "SELECT MAX(codigo_cliente) as max_codigo FROM clientes"
        result = db.fetch_one(query)
        return (result['max_codigo'] or 0) + 1
