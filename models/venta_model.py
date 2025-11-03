from database.connection import db

# ============ VENTA MODEL ============
class VentaModel:
    """Modelo para gestionar ventas"""
    
    @staticmethod
    def get_all():
        """Obtiene todas las ventas"""
        query = """
        SELECT v.*,
               c.nombre || ' ' || c.apellido as cliente_nombre,
               u.name || ' ' || u.lastname as usuario_nombre
        FROM ventas v
        LEFT JOIN clientes c ON v.cliente_id = c.id
        INNER JOIN usuarios u ON v.usuario_id = u.id
        WHERE v.estado = 1
        ORDER BY v.fecha DESC
        """
        return db.fetch_all(query)
    
    @staticmethod
    def get_by_id(venta_id):
        """Obtiene una venta por ID con sus detalles"""
        query_venta = """
        SELECT v.*,
               c.nombre || ' ' || c.apellido as cliente_nombre,
               u.name || ' ' || u.lastname as usuario_nombre
        FROM ventas v
        LEFT JOIN clientes c ON v.cliente_id = c.id
        INNER JOIN usuarios u ON v.usuario_id = u.id
        WHERE v.id = ?
        """
        
        query_detalle = """
        SELECT dv.*,
               p.codigo as producto_codigo,
               p.descripcion as producto_descripcion
        FROM detalle_ventas dv
        INNER JOIN productos p ON dv.producto_id = p.id
        WHERE dv.venta_id = ?
        """
        
        venta = db.fetch_one(query_venta, (venta_id,))
        if venta:
            venta['detalles'] = db.fetch_all(query_detalle, (venta_id,))
        
        return venta
    
    @staticmethod
    def create(cliente_id, usuario_id, fecha, total, tipo_pago, codigo_venta, observacion=None):
        """Crea una nueva venta"""
        query = """
        INSERT INTO ventas 
        (cliente_id, usuario_id, fecha, total, tipo_pago, observacion, codigo_venta, estado, estado_venta)
        VALUES (?, ?, ?, ?, ?, ?, ?, 1, 1)
        """
        params = (cliente_id, usuario_id, fecha, total, tipo_pago, observacion, codigo_venta)
        return db.execute_query(query, params)
    
    @staticmethod
    def add_detalle(venta_id, producto_id, cantidad, precio_unitario, subtotal):
        """Agrega un detalle a una venta"""
        query = """
        INSERT INTO detalle_ventas 
        (venta_id, producto_id, cantidad, precio_unitario, subtotal, status)
        VALUES (?, ?, ?, ?, ?, 1)
        """
        params = (venta_id, producto_id, cantidad, precio_unitario, subtotal)
        return db.execute_query(query, params)
    
    @staticmethod
    def get_next_codigo():
        """Obtiene el siguiente código de venta"""
        query = "SELECT MAX(codigo_venta) as max_codigo FROM ventas"
        result = db.fetch_one(query)
        return (result['max_codigo'] or 0) + 1
    
    @staticmethod
    def anular_venta(venta_id):
        """Anula una venta (cambia estado_venta a 0)"""
        query = "UPDATE ventas SET estado_venta = 0 WHERE id = ?"
        return db.execute_query(query, (venta_id,))
    
    @staticmethod
    def get_ventas_by_fecha(fecha_inicio, fecha_fin):
        """Obtiene ventas en un rango de fechas"""
        query = """
        SELECT v.*,
               c.nombre || ' ' || c.apellido as cliente_nombre,
               u.name || ' ' || u.lastname as usuario_nombre
        FROM ventas v
        LEFT JOIN clientes c ON v.cliente_id = c.id
        INNER JOIN usuarios u ON v.usuario_id = u.id
        WHERE DATE(v.fecha) BETWEEN DATE(?) AND DATE(?) AND v.estado = 1
        ORDER BY v.fecha DESC
        """
        return db.fetch_all(query, (fecha_inicio, fecha_fin))