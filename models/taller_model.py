"""
Modelo de Taller
Gestiona las operaciones del taller mecánico
"""
from database.connection import db

class MotoModel:
    """Modelo para gestionar motos"""
    
    @staticmethod
    def get_all():
        """Obtiene todas las motos activas con información del cliente"""
        query = """
        SELECT m.*, c.nombre || ' ' || c.apellido as cliente_nombre
        FROM motos m
        INNER JOIN clientes c ON m.cliente_id = c.id
        WHERE m.estado = 1
        ORDER BY m.patente
        """
        return db.fetch_all(query)
    
    @staticmethod
    def create(cliente_id, patente, marca, modelo, anio, color, observaciones):
        """Crea una nueva moto"""
        query = """
        INSERT INTO motos (cliente_id, patente, marca, modelo, anio, color, observaciones, estado)
        VALUES (?, ?, ?, ?, ?, ?, ?, 1)
        """
        return db.execute_query(query, (cliente_id, patente, marca, modelo, anio, color, observaciones))

class ServicioModel:
    """Modelo para gestionar servicios del taller"""
    
    @staticmethod
    def get_all():
        """Obtiene todos los servicios activos"""
        query = "SELECT * FROM servicios WHERE estado = 1 ORDER BY nombre"
        return db.fetch_all(query)
    
    @staticmethod
    def create(nombre, descripcion, precio_base):
        """Crea un nuevo servicio"""
        query = "INSERT INTO servicios (nombre, descripcion, precio_base, estado) VALUES (?, ?, ?, 1)"
        return db.execute_query(query, (nombre, descripcion, precio_base))

class TallerModel:
    """Modelo para gestionar órdenes de taller"""
    
    @staticmethod
    def get_all_ordenes():
        """Obtiene todas las órdenes con información relacionada"""
        query = """
        SELECT 
            o.*,
            m.patente,
            m.marca || ' ' || m.modelo as moto_descripcion,
            c.nombre || ' ' || c.apellido as cliente_nombre,
            u.name || ' ' || u.lastname as mecanico_nombre
        FROM ordenes_taller o
        INNER JOIN motos m ON o.moto_id = m.id
        INNER JOIN clientes c ON m.cliente_id = c.id
        INNER JOIN usuarios u ON o.mecanico_id = u.id
        ORDER BY o.fecha_ingreso DESC
        """
        return db.fetch_all(query)
    
    @staticmethod
    def get_orden_by_id(orden_id):
        """Obtiene una orden con todos sus detalles"""
        query_orden = """
        SELECT 
            o.*,
            m.patente,
            m.marca || ' ' || m.modelo as moto_descripcion,
            c.nombre || ' ' || c.apellido as cliente_nombre
        FROM ordenes_taller o
        INNER JOIN motos m ON o.moto_id = m.id
        INNER JOIN clientes c ON m.cliente_id = c.id
        WHERE o.id = ?
        """
        
        query_servicios = """
        SELECT ds.*, s.nombre as servicio_nombre
        FROM detalle_servicios_taller ds
        INNER JOIN servicios s ON ds.servicio_id = s.id
        WHERE ds.orden_id = ?
        """
        
        query_repuestos = """
        SELECT r.*, p.descripcion as producto_descripcion
        FROM repuestos_usados r
        INNER JOIN productos p ON r.producto_id = p.id
        WHERE r.orden_id = ?
        """
        
        orden = db.fetch_one(query_orden, (orden_id,))
        if orden:
            orden['servicios'] = db.fetch_all(query_servicios, (orden_id,))
            orden['repuestos'] = db.fetch_all(query_repuestos, (orden_id,))
        
        return orden
    
    @staticmethod
    def create_orden(moto_id, mecanico_id, fecha_ingreso, diagnostico, observaciones):
        """Crea una nueva orden de taller"""
        query = """
        INSERT INTO ordenes_taller 
        (moto_id, mecanico_id, fecha_ingreso, diagnostico, observaciones, estado_orden, total)
        VALUES (?, ?, ?, ?, ?, 'pendiente', 0)
        """
        return db.execute_query(query, (moto_id, mecanico_id, fecha_ingreso, diagnostico, observaciones))
    
    @staticmethod
    def update_estado_orden(orden_id, nuevo_estado):
        """Actualiza el estado de una orden"""
        query = "UPDATE ordenes_taller SET estado_orden = ? WHERE id = ?"
        return db.execute_query(query, (nuevo_estado, orden_id))
    
    @staticmethod
    def add_servicio(orden_id, servicio_id, cantidad, precio_unitario, subtotal):
        """Agrega un servicio a una orden"""
        query = """
        INSERT INTO detalle_servicios_taller (orden_id, servicio_id, cantidad, precio_unitario, subtotal)
        VALUES (?, ?, ?, ?, ?)
        """
        result = db.execute_query(query, (orden_id, servicio_id, cantidad, precio_unitario, subtotal))
        
        # Actualizar total de la orden
        TallerModel.recalcular_total(orden_id)
        return result
    
    @staticmethod
    def add_repuesto(orden_id, producto_id, cantidad, precio_unitario, subtotal):
        """Agrega un repuesto a una orden"""
        query = """
        INSERT INTO repuestos_usados (orden_id, producto_id, cantidad, precio_unitario, subtotal)
        VALUES (?, ?, ?, ?, ?)
        """
        result = db.execute_query(query, (orden_id, producto_id, cantidad, precio_unitario, subtotal))
        
        # Actualizar total de la orden
        TallerModel.recalcular_total(orden_id)
        return result
    
    @staticmethod
    def recalcular_total(orden_id):
        """Recalcula el total de una orden sumando servicios y repuestos"""
        query = """
        UPDATE ordenes_taller 
        SET total = (
            SELECT COALESCE(SUM(subtotal), 0) 
            FROM detalle_servicios_taller 
            WHERE orden_id = ?
        ) + (
            SELECT COALESCE(SUM(subtotal), 0) 
            FROM repuestos_usados 
            WHERE orden_id = ?
        )
        WHERE id = ?
        """
        return db.execute_query(query, (orden_id, orden_id, orden_id))