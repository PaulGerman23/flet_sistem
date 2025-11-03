"""
Vista de Ventas
Gestión de ventas y facturación
"""
import flet as ft
from datetime import datetime
from models.producto_model import ProductoModel
from models.cliente_model import ClienteModel
from models.venta_model import VentaModel

class VentasView:
    """Vista para gestionar ventas"""
    
    def __init__(self, page: ft.Page, user):
        super().__init__()
        self.page = page
        self.user = user
        self.carrito = []
        self.total = 0
        
        # Buscador de productos
        self.producto_search = ft.TextField(
            label="Buscar producto (código o descripción)",
            on_submit=self.agregar_producto,
            prefix_icon=ft.icons.SEARCH,
            expand=True,
        )
        
        # Dropdown de clientes
        self.clientes = ClienteModel.get_all()
        self.cliente_dropdown = ft.Dropdown(
            label="Cliente (opcional)",
            options=[
                ft.dropdown.Option(str(c['id']), f"{c['nombre']} {c['apellido']}")
                for c in self.clientes
            ],
            width=300,
        )
        
        # Tipo de pago
        self.tipo_pago_dropdown = ft.Dropdown(
            label="Tipo de Pago",
            value="Efectivo",
            options=[
                ft.dropdown.Option("Efectivo"),
                ft.dropdown.Option("Tarjeta"),
                ft.dropdown.Option("Transferencia"),
            ],
            width=200,
        )
        
        # Tabla del carrito
        self.carrito_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Código")),
                ft.DataColumn(ft.Text("Descripción")),
                ft.DataColumn(ft.Text("Cantidad")),
                ft.DataColumn(ft.Text("P. Unit.")),
                ft.DataColumn(ft.Text("Subtotal")),
                ft.DataColumn(ft.Text("Acciones")),
            ],
            rows=[],
        )
        
        # Total
        self.total_text = ft.Text("$0.00", size=32, weight=ft.FontWeight.BOLD)
    
    def agregar_producto(self, e):
        """Busca y agrega un producto al carrito"""
        search_term = self.producto_search.value
        
        if not search_term:
            return
        
        # Intentar buscar por código primero
        if search_term.isdigit():
            producto = ProductoModel.get_by_codigo(int(search_term))
        else:
            # Buscar por descripción
            productos = ProductoModel.search(search_term)
            producto = productos[0] if productos else None
        
        if not producto:
            self.show_snackbar("Producto no encontrado", ft.colors.RED)
            return
        
        if producto['stock'] <= 0:
            self.show_snackbar("Producto sin stock", ft.colors.RED)
            return
        
        # Verificar si ya está en el carrito
        for item in self.carrito:
            if item['id'] == producto['id']:
                if item['cantidad'] < producto['stock']:
                    item['cantidad'] += 1
                    item['subtotal'] = item['cantidad'] * item['precio_unitario']
                else:
                    self.show_snackbar("No hay suficiente stock", ft.colors.RED)
                    return
                self.actualizar_carrito()
                self.producto_search.value = ""
                self.producto_search.update()
                return
        
        # Agregar nuevo producto
        self.carrito.append({
            'id': producto['id'],
            'codigo': producto['codigo'],
            'descripcion': producto['descripcion'],
            'cantidad': 1,
            'precio_unitario': producto['precio_venta'],
            'subtotal': producto['precio_venta'],
            'stock_disponible': producto['stock']
        })
        
        self.actualizar_carrito()
        self.producto_search.value = ""
        self.producto_search.update()
    
    def actualizar_carrito(self):
        """Actualiza la visualización del carrito"""
        self.carrito_table.rows.clear()
        self.total = 0
        
        for item in self.carrito:
            self.total += item['subtotal']
            
            self.carrito_table.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(item['codigo']))),
                        ft.DataCell(ft.Text(item['descripcion'])),
                        ft.DataCell(
                            ft.Row([
                                ft.IconButton(
                                    icon=ft.icons.REMOVE,
                                    on_click=lambda e, i=item: self.modificar_cantidad(i, -1),
                                    icon_size=16,
                                ),
                                ft.Text(str(item['cantidad'])),
                                ft.IconButton(
                                    icon=ft.icons.ADD,
                                    on_click=lambda e, i=item: self.modificar_cantidad(i, 1),
                                    icon_size=16,
                                ),
                            ], spacing=0)
                        ),
                        ft.DataCell(ft.Text(f"${item['precio_unitario']:.2f}")),
                        ft.DataCell(ft.Text(f"${item['subtotal']:.2f}")),
                        ft.DataCell(
                            ft.IconButton(
                                icon=ft.icons.DELETE,
                                on_click=lambda e, i=item: self.eliminar_item(i),
                                icon_color=ft.colors.RED,
                            )
                        ),
                    ]
                )
            )
        
        self.total_text.value = f"${self.total:.2f}"
        self.update()
    
    def modificar_cantidad(self, item, cambio):
        """Modifica la cantidad de un item en el carrito"""
        nueva_cantidad = item['cantidad'] + cambio
        
        if nueva_cantidad <= 0:
            self.eliminar_item(item)
            return
        
        if nueva_cantidad > item['stock_disponible']:
            self.show_snackbar("No hay suficiente stock", ft.colors.RED)
            return
        
        item['cantidad'] = nueva_cantidad
        item['subtotal'] = item['cantidad'] * item['precio_unitario']
        self.actualizar_carrito()
    
    def eliminar_item(self, item):
        """Elimina un item del carrito"""
        self.carrito.remove(item)
        self.actualizar_carrito()
    
    def finalizar_venta(self, e):
        """Procesa y guarda la venta"""
        if not self.carrito:
            self.show_snackbar("El carrito está vacío", ft.colors.RED)
            return
        
        try:
            # Crear la venta
            codigo_venta = VentaModel.get_next_codigo()
            cliente_id = int(self.cliente_dropdown.value) if self.cliente_dropdown.value else None
            
            venta_id = VentaModel.create(
                cliente_id=cliente_id,
                usuario_id=self.user['id'],
                fecha=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                total=self.total,
                tipo_pago=self.tipo_pago_dropdown.value,
                codigo_venta=codigo_venta
            )
            
            # Agregar detalles de la venta
            for item in self.carrito:
                VentaModel.add_detalle(
                    venta_id=venta_id,
                    producto_id=item['id'],
                    cantidad=item['cantidad'],
                    precio_unitario=item['precio_unitario'],
                    subtotal=item['subtotal']
                )
                
                # Actualizar stock
                ProductoModel.update_stock(item['id'], -item['cantidad'])
            
            self.show_snackbar("Venta registrada exitosamente", ft.colors.GREEN)
            self.limpiar_venta()
            
        except Exception as ex:
            self.show_snackbar(f"Error al procesar venta: {str(ex)}", ft.colors.RED)
    
    def limpiar_venta(self):
        """Limpia el formulario de venta"""
        self.carrito = []
        self.cliente_dropdown.value = None
        self.tipo_pago_dropdown.value = "Efectivo"
        self.actualizar_carrito()
    
    def show_snackbar(self, message, color):
        """Muestra un snackbar"""
        self.page.snack_bar = ft.SnackBar(content=ft.Text(message), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()
    
    def build(self):
        """Construye la vista de ventas"""
        return ft.Column(
            [
                ft.Text("Punto de Venta", size=28, weight=ft.FontWeight.BOLD),
                ft.Divider(height=20),
                
                # Formulario de venta
                ft.Row([
                    self.producto_search,
                    self.cliente_dropdown,
                    self.tipo_pago_dropdown,
                ]),
                
                ft.Divider(height=10),
                
                # Carrito
                ft.Container(
                    content=ft.Column([
                        self.carrito_table,
                    ], scroll=ft.ScrollMode.AUTO),
                    border=ft.border.all(1, ft.colors.OUTLINE),
                    border_radius=8,
                    padding=10,
                    expand=True,
                ),
                
                # Total y botones
                ft.Row([
                    ft.Column([
                        ft.Text("Total:", size=16),
                        self.total_text,
                    ]),
                    ft.ElevatedButton(
                        "Limpiar",
                        icon=ft.icons.CLEAR,
                        on_click=lambda e: self.limpiar_venta(),
                    ),
                    ft.ElevatedButton(
                        "Finalizar Venta",
                        icon=ft.icons.SHOPPING_CART_CHECKOUT,
                        on_click=self.finalizar_venta,
                        bgcolor=ft.colors.GREEN,
                    ),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
            ],
            expand=True,
            spacing=10,
        )