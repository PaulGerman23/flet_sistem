"""
Inicialización de la base de datos
Crea todas las tablas necesarias para el sistema
"""
from database.connection import db
import hashlib

def init_database():
    """Crea todas las tablas del sistema"""
    
    # SQL para crear todas las tablas
    tables = [
        # Tabla categorías
        """
        CREATE TABLE IF NOT EXISTS categorias (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            estado INTEGER DEFAULT 1
        )
        """,
        
        # Tabla proveedores
        """
        CREATE TABLE IF NOT EXISTS proveedores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            razon_social TEXT NOT NULL,
            codigo_proveedor INTEGER UNIQUE NOT NULL,
            cuit TEXT NOT NULL UNIQUE,
            nombre_contacto TEXT,
            telefono TEXT,
            direccion TEXT,
            email TEXT,
            condicion_iva TEXT CHECK (
                condicion_iva IN (
                    'Responsable Inscripto',
                    'Monotributista',
                    'Exento',
                    'Consumidor Final'
                )
            ) NOT NULL,
            estado INTEGER DEFAULT 1
        )
        """,
        
        # Tabla productos
        """
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo INTEGER UNIQUE NOT NULL,
            descripcion TEXT,
            precio_costo REAL NOT NULL,
            precio_venta REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0,
            stock_minimo INTEGER DEFAULT 5,
            categoria_id INTEGER,
            proveedor_id INTEGER,
            estado INTEGER DEFAULT 1,
            FOREIGN KEY (categoria_id) REFERENCES categorias(id),
            FOREIGN KEY (proveedor_id) REFERENCES proveedores(id)
        )
        """,
        
        # Tabla clientes
        """
        CREATE TABLE IF NOT EXISTS clientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            apellido TEXT NOT NULL,
            codigo_cliente INTEGER UNIQUE NOT NULL,
            telefono TEXT,
            email TEXT,
            direccion TEXT,
            dni TEXT,
            cuit TEXT UNIQUE,
            condicion_iva TEXT CHECK (
                condicion_iva IN (
                    'Responsable Inscripto',
                    'Monotributista',
                    'Exento',
                    'Consumidor Final'
                )
            ) NOT NULL,
            estado INTEGER DEFAULT 1
        )
        """,
        
        # Tabla rol_usuarios
        """
        CREATE TABLE IF NOT EXISTS rol_usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL UNIQUE CHECK (
                tipo IN (
                    'superadmin',
                    'admin',
                    'ventas',
                    'caja',
                    'mecanico'
                )
            )
        )
        """,
        
        # Tabla usuarios
        """
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            lastname TEXT NOT NULL,
            dni TEXT UNIQUE NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password BLOB NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            address TEXT,
            rol_id INTEGER NOT NULL,
            status INTEGER DEFAULT 1,
            FOREIGN KEY (rol_id) REFERENCES rol_usuarios(id)
        )
        """,
        
        # Tabla ventas
        """
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            usuario_id INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            total REAL NOT NULL,
            tipo_pago TEXT NOT NULL,
            observacion TEXT,
            codigo_venta INTEGER UNIQUE NOT NULL,
            estado INTEGER DEFAULT 1,
            estado_venta INTEGER DEFAULT 1,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id),
            FOREIGN KEY (usuario_id) REFERENCES usuarios(id)
        )
        """,
        
        # Tabla detalle_ventas
        """
        CREATE TABLE IF NOT EXISTS detalle_ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            venta_id INTEGER NOT NULL,
            producto_id INTEGER NOT NULL,
            cantidad INTEGER NOT NULL,
            precio_unitario REAL NOT NULL,
            subtotal REAL NOT NULL,
            status INTEGER DEFAULT 1,
            FOREIGN KEY (venta_id) REFERENCES ventas(id),
            FOREIGN KEY (producto_id) REFERENCES productos(id)
        )
        """,
        
        # Tabla motos
        """
        CREATE TABLE IF NOT EXISTS motos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            patente TEXT NOT NULL UNIQUE,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            anio INTEGER,
            color TEXT,
            observaciones TEXT,
            estado INTEGER DEFAULT 1,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
        """,
        
        # Tabla servicios
        """
        CREATE TABLE IF NOT EXISTS servicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL UNIQUE,
            descripcion TEXT,
            precio_base REAL NOT NULL,
            estado INTEGER DEFAULT 1
        )
        """,
        
        # Tabla ordenes_taller
        """
        CREATE TABLE IF NOT EXISTS ordenes_taller (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            moto_id INTEGER NOT NULL,
            mecanico_id INTEGER NOT NULL,
            fecha_ingreso TEXT NOT NULL,
            fecha_egreso TEXT,
            diagnostico TEXT,
            observaciones TEXT,
            estado_orden TEXT CHECK (
                estado_orden IN ('pendiente', 'en_proceso', 'finalizado', 'cancelado')
            ) DEFAULT 'pendiente',
            total REAL DEFAULT 0,
            FOREIGN KEY (moto_id) REFERENCES motos(id),
            FOREIGN KEY (mecanico_id) REFERENCES usuarios(id)
        )
        """,
        
        # Tabla detalle_servicios_taller
        """
        CREATE TABLE IF NOT EXISTS detalle_servicios_taller (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            orden_id INTEGER NOT NULL,
            servicio_id INTEGER NOT NULL,
            cantidad INTEGER DEFAULT 1,
            precio_unitario REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (orden_id) REFERENCES ordenes_taller(id),
            FOREIGN KEY (servicio_id) REFERENCES servicios(id)
        )
        """,
        
        # Tabla repuestos_usados
        """
        CREATE TABLE IF NOT EXISTS repuestos_usados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            orden_id INTEGER NOT NULL,
            producto_id INTEGER NOT NULL,
            cantidad INTEGER NOT NULL,
            precio_unitario REAL NOT NULL,
            subtotal REAL NOT NULL,
            FOREIGN KEY (orden_id) REFERENCES ordenes_taller(id),
            FOREIGN KEY (producto_id) REFERENCES productos(id)
        )
        """
    ]
    
    # Crear todas las tablas
    for table_sql in tables:
        db.execute_query(table_sql)
    
    print("✅ Tablas creadas exitosamente")
    
    # Insertar roles predeterminados
    insert_default_roles()
    
    # Crear usuario admin por defecto
    create_default_admin()

def insert_default_roles():
    """Inserta los roles predeterminados del sistema"""
    roles = [
        'superadmin',
        'admin',
        'ventas',
        'caja',
        'mecanico'
    ]
    
    for rol in roles:
        query = "INSERT OR IGNORE INTO rol_usuarios (tipo) VALUES (?)"
        db.execute_query(query, (rol,))
    
    print("✅ Roles insertados correctamente")

def create_default_admin():
    """Crea un usuario administrador por defecto"""
    # Hash de la contraseña "admin123"
    password = hashlib.sha256("admin123".encode()).hexdigest()
    
    query = """
    INSERT OR IGNORE INTO usuarios 
    (name, lastname, dni, username, password, email, phone, address, rol_id, status)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """
    
    params = (
        "Admin",
        "Sistema",
        "00000000",
        "admin",
        password,
        "admin@motoshop.com",
        "0000000000",
        "Dirección",
        1,  # rol_id = 1 (superadmin)
        1   # status = 1 (activo)
    )
    
    db.execute_query(query, params)
    print("✅ Usuario admin creado: username='admin', password='admin123'")

if __name__ == "__main__":
    print("Inicializando base de datos...")
    init_database()
    print("✅ Base de datos inicializada correctamente")