"""
Modelo de Producto
Gestiona las operaciones CRUD de productos e inventario
"""
from database.connection import db

class ProductoModel:
    """Modelo para gestionar productos del inventario"""
    
    @staticmethod
    def get_all():
        """Obtiene todos los productos activos con información de categoría y proveedor"""
        query = """
        SELECT 
            p.*,
            c.nombre as categoria_nombre,
            pr.razon_social as proveedor_nombre
        FROM productos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        LEFT JOIN proveedores pr ON p.proveedor_id = pr.id
        WHERE p.estado = 1
        ORDER BY p.descripcion
        """
        return db.fetch_all(query)
    
    @staticmethod
    def get_by_id(producto_id):
        """Obtiene un producto por su ID"""
        query = """
        SELECT 
            p.*,
            c.nombre as categoria_nombre,
            pr.razon_social as proveedor_nombre
        FROM productos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        LEFT JOIN proveedores pr ON p.proveedor_id = pr.id
        WHERE p.id = ? AND p.estado = 1
        """
        return db.fetch_one(query, (producto_id,))
    
    @staticmethod
    def get_by_codigo(codigo):
        """Obtiene un producto por su código"""
        query = """
        SELECT 
            p.*,
            c.nombre as categoria_nombre,
            pr.razon_social as proveedor_nombre
        FROM productos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        LEFT JOIN proveedores pr ON p.proveedor_id = pr.id
        WHERE p.codigo = ? AND p.estado = 1
        """
        return db.fetch_one(query, (codigo,))
    
    @staticmethod
    def create(codigo, descripcion, precio_costo, precio_venta, stock, stock_minimo, categoria_id, proveedor_id):
        """Crea un nuevo producto"""
        query = """
        INSERT INTO productos 
        (codigo, descripcion, precio_costo, precio_venta, stock, stock_minimo, categoria_id, proveedor_id, estado)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
        """
        params = (codigo, descripcion, precio_costo, precio_venta, stock, stock_minimo, categoria_id, proveedor_id)
        return db.execute_query(query, params)
    
    @staticmethod
    def update(producto_id, codigo, descripcion, precio_costo, precio_venta, stock, stock_minimo, categoria_id, proveedor_id):
        """Actualiza un producto existente"""
        query = """
        UPDATE productos 
        SET codigo = ?, descripcion = ?, precio_costo = ?, precio_venta = ?, 
            stock = ?, stock_minimo = ?, categoria_id = ?, proveedor_id = ?
        WHERE id = ?
        """
        params = (codigo, descripcion, precio_costo, precio_venta, stock, stock_minimo, categoria_id, proveedor_id, producto_id)
        return db.execute_query(query, params)
    
    @staticmethod
    def delete(producto_id):
        """Desactiva un producto (soft delete)"""
        query = "UPDATE productos SET estado = 0 WHERE id = ?"
        return db.execute_query(query, (producto_id,))
    
    @staticmethod
    def update_stock(producto_id, cantidad):
        """Actualiza el stock de un producto (suma o resta)"""
        query = "UPDATE productos SET stock = stock + ? WHERE id = ?"
        return db.execute_query(query, (cantidad, producto_id))
    
    @staticmethod
    def set_stock(producto_id, nuevo_stock):
        """Establece el stock de un producto a un valor específico"""
        query = "UPDATE productos SET stock = ? WHERE id = ?"
        return db.execute_query(query, (nuevo_stock, producto_id))
    
    @staticmethod
    def get_low_stock():
        """Obtiene productos con stock bajo (menor al stock mínimo)"""
        query = """
        SELECT 
            p.*,
            c.nombre as categoria_nombre,
            pr.razon_social as proveedor_nombre
        FROM productos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        LEFT JOIN proveedores pr ON p.proveedor_id = pr.id
        WHERE p.stock <= p.stock_minimo AND p.estado = 1
        ORDER BY p.stock ASC
        """
        return db.fetch_all(query)
    
    @staticmethod
    def search(search_term):
        """Busca productos por código o descripción"""
        query = """
        SELECT 
            p.*,
            c.nombre as categoria_nombre,
            pr.razon_social as proveedor_nombre
        FROM productos p
        LEFT JOIN categorias c ON p.categoria_id = c.id
        LEFT JOIN proveedores pr ON p.proveedor_id = pr.id
        WHERE (p.codigo LIKE ? OR p.descripcion LIKE ?) AND p.estado = 1
        ORDER BY p.descripcion
        """
        search_pattern = f"%{search_term}%"
        return db.fetch_all(query, (search_pattern, search_pattern))
    
    @staticmethod
    def get_next_codigo():
        """Obtiene el siguiente código disponible para un producto"""
        query = "SELECT MAX(codigo) as max_codigo FROM productos"
        result = db.fetch_one(query)
        return (result['max_codigo'] or 0) + 1

class CategoriaModel:
    """Modelo para gestionar categorías de productos"""
    
    @staticmethod
    def get_all():
        """Obtiene todas las categorías activas"""
        query = "SELECT * FROM categorias WHERE estado = 1 ORDER BY nombre"
        return db.fetch_all(query)
    
    @staticmethod
    def create(nombre):
        """Crea una nueva categoría"""
        query = "INSERT INTO categorias (nombre, estado) VALUES (?, 1)"
        return db.execute_query(query, (nombre,))
    
    @staticmethod
    def update(categoria_id, nombre):
        """Actualiza una categoría"""
        query = "UPDATE categorias SET nombre = ? WHERE id = ?"
        return db.execute_query(query, (nombre, categoria_id))
    
    @staticmethod
    def delete(categoria_id):
        """Desactiva una categoría"""
        query = "UPDATE categorias SET estado = 0 WHERE id = ?"
        return db.execute_query(query, (categoria_id,))

class ProveedorModel:
    """Modelo para gestionar proveedores"""
    
    @staticmethod
    def get_all():
        """Obtiene todos los proveedores activos"""
        query = "SELECT * FROM proveedores WHERE estado = 1 ORDER BY razon_social"
        return db.fetch_all(query)
    
    @staticmethod
    def get_by_id(proveedor_id):
        """Obtiene un proveedor por ID"""
        query = "SELECT * FROM proveedores WHERE id = ? AND estado = 1"
        return db.fetch_one(query, (proveedor_id,))
    
    @staticmethod
    def create(razon_social, codigo_proveedor, cuit, nombre_contacto, telefono, direccion, email, condicion_iva):
        """Crea un nuevo proveedor"""
        query = """
        INSERT INTO proveedores 
        (razon_social, codigo_proveedor, cuit, nombre_contacto, telefono, direccion, email, condicion_iva, estado)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 1)
        """
        params = (razon_social, codigo_proveedor, cuit, nombre_contacto, telefono, direccion, email, condicion_iva)
        return db.execute_query(query, params)
    
    @staticmethod
    def get_next_codigo():
        """Obtiene el siguiente código de proveedor disponible"""
        query = "SELECT MAX(codigo_proveedor) as max_codigo FROM proveedores"
        result = db.fetch_one(query)
        return (result['max_codigo'] or 0) + 1