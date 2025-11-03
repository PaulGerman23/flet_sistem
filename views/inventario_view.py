"""
Vista de Inventario
Gestión completa de productos, categorías y stock
"""
import flet as ft
from models.producto_model import ProductoModel, CategoriaModel, ProveedorModel

class InventarioView:
    """Vista para gestionar el inventario de productos"""
    
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.productos = []
        self.categorias = []
        self.proveedores = []
        self.selected_producto = None
        
        # Buscador
        self.search_field = ft.TextField(
            label="Buscar producto",
            prefix_icon=ft.icons.SEARCH,
            on_change=self.handle_search,
            width=300,
        )
        
        # Tabla de productos
        self.productos_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Código", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Descripción", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Categoría", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Stock", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("P. Costo", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("P. Venta", weight=ft.FontWeight.BOLD)),
                ft.DataColumn(ft.Text("Acciones", weight=ft.FontWeight.BOLD)),
            ],
            rows=[],
        )
        
        # Cargar datos iniciales
        self.load_productos()
        self.load_categorias()
        self.load_proveedores()
    
    def load_productos(self):
        """Carga todos los productos"""
        self.productos = ProductoModel.get_all()
        self.update_table()
    
    def load_categorias(self):
        """Carga todas las categorías"""
        self.categorias = CategoriaModel.get_all()
    
    def load_proveedores(self):
        """Carga todos los proveedores"""
        self.proveedores = ProveedorModel.get_all()
    
    def update_table(self):
        """Actualiza la tabla de productos"""
        self.productos_table.rows.clear()
        
        for producto in self.productos:
            # Color de stock
            stock_color = ft.colors.RED if producto['stock'] <= producto.get('stock_minimo', 5) else ft.colors.GREEN
            
            self.productos_table.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(producto['codigo']))),
                        ft.DataCell(ft.Text(producto['descripcion'] or '')),
                        ft.DataCell(ft.Text(producto.get('categoria_nombre', 'Sin categoría'))),
                        ft.DataCell(ft.Text(str(producto['stock']), color=stock_color, weight=ft.FontWeight.BOLD)),
                        ft.DataCell(ft.Text(f"${producto['precio_costo']:.2f}")),
                        ft.DataCell(ft.Text(f"${producto['precio_venta']:.2f}")),
                        ft.DataCell(
                            ft.Row(
                                [
                                    ft.IconButton(
                                        icon=ft.icons.EDIT,
                                        tooltip="Editar",
                                        on_click=lambda e, p=producto: self.show_edit_dialog(p),
                                        icon_color=ft.colors.BLUE,
                                    ),
                                    ft.IconButton(
                                        icon=ft.icons.DELETE,
                                        tooltip="Eliminar",
                                        on_click=lambda e, p=producto: self.delete_producto(p['id']),
                                        icon_color=ft.colors.RED,
                                    ),
                                ],
                                spacing=0,
                            )
                        ),
                    ],
                )
            )
        
        self.update()
    
    def handle_search(self, e):
        """Maneja la búsqueda de productos"""
        search_term = e.control.value
        
        if search_term:
            self.productos = ProductoModel.search(search_term)
        else:
            self.productos = ProductoModel.get_all()
        
        self.update_table()
    
    def show_add_dialog(self, e):
        """Muestra el diálogo para agregar producto"""
        # Campos del formulario
        codigo_field = ft.TextField(
            label="Código",
            value=str(ProductoModel.get_next_codigo()),
            keyboard_type=ft.KeyboardType.NUMBER,
        )
        descripcion_field = ft.TextField(label="Descripción")
        precio_costo_field = ft.TextField(
            label="Precio Costo",
            keyboard_type=ft.KeyboardType.NUMBER,
            prefix_text="$",
        )
        precio_venta_field = ft.TextField(
            label="Precio Venta",
            keyboard_type=ft.KeyboardType.NUMBER,
            prefix_text="$",
        )
        stock_field = ft.TextField(
            label="Stock Inicial",
            value="0",
            keyboard_type=ft.KeyboardType.NUMBER,
        )
        stock_minimo_field = ft.TextField(
            label="Stock Mínimo",
            value="5",
            keyboard_type=ft.KeyboardType.NUMBER,
        )
        
        categoria_dropdown = ft.Dropdown(
            label="Categoría",
            options=[ft.dropdown.Option(str(c['id']), c['nombre']) for c in self.categorias],
        )
        
        proveedor_dropdown = ft.Dropdown(
            label="Proveedor",
            options=[ft.dropdown.Option(str(p['id']), p['razon_social']) for p in self.proveedores],
        )
        
        def save_producto(e):
            try:
                ProductoModel.create(
                    int(codigo_field.value),
                    descripcion_field.value,
                    float(precio_costo_field.value),
                    float(precio_venta_field.value),
                    int(stock_field.value),
                    int(stock_minimo_field.value),
                    int(categoria_dropdown.value) if categoria_dropdown.value else None,
                    int(proveedor_dropdown.value) if proveedor_dropdown.value else None,
                )
                
                dialog.open = False
                self.page.update()
                self.load_productos()
                
                self.show_snackbar("Producto agregado exitosamente", ft.colors.GREEN)
            except Exception as ex:
                self.show_snackbar(f"Error: {str(ex)}", ft.colors.RED)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Agregar Producto"),
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.ResponsiveRow([
                            ft.Container(codigo_field, col={"sm": 12, "md": 6}),
                            ft.Container(descripcion_field, col={"sm": 12, "md": 6}),
                        ]),
                        ft.ResponsiveRow([
                            ft.Container(precio_costo_field, col={"sm": 12, "md": 6}),
                            ft.Container(precio_venta_field, col={"sm": 12, "md": 6}),
                        ]),
                        ft.ResponsiveRow([
                            ft.Container(stock_field, col={"sm": 12, "md": 6}),
                            ft.Container(stock_minimo_field, col={"sm": 12, "md": 6}),
                        ]),
                        ft.ResponsiveRow([
                            ft.Container(categoria_dropdown, col={"sm": 12, "md": 6}),
                            ft.Container(proveedor_dropdown, col={"sm": 12, "md": 6}),
                        ]),
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    tight=True,
                ),
                width=600,
                height=400,
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.close_dialog(dialog)),
                ft.ElevatedButton("Guardar", on_click=save_producto),
            ],
        )
        
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def show_edit_dialog(self, producto):
        """Muestra el diálogo para editar producto"""
        # Similar al add_dialog pero con valores precargados
        codigo_field = ft.TextField(label="Código", value=str(producto['codigo']))
        descripcion_field = ft.TextField(label="Descripción", value=producto['descripcion'] or '')
        precio_costo_field = ft.TextField(label="Precio Costo", value=str(producto['precio_costo']), prefix_text="$")
        precio_venta_field = ft.TextField(label="Precio Venta", value=str(producto['precio_venta']), prefix_text="$")
        stock_field = ft.TextField(label="Stock", value=str(producto['stock']))
        stock_minimo_field = ft.TextField(label="Stock Mínimo", value=str(producto.get('stock_minimo', 5)))
        
        categoria_dropdown = ft.Dropdown(
            label="Categoría",
            value=str(producto['categoria_id']) if producto['categoria_id'] else None,
            options=[ft.dropdown.Option(str(c['id']), c['nombre']) for c in self.categorias],
        )
        
        proveedor_dropdown = ft.Dropdown(
            label="Proveedor",
            value=str(producto['proveedor_id']) if producto['proveedor_id'] else None,
            options=[ft.dropdown.Option(str(p['id']), p['razon_social']) for p in self.proveedores],
        )
        
        def update_producto(e):
            try:
                ProductoModel.update(
                    producto['id'],
                    int(codigo_field.value),
                    descripcion_field.value,
                    float(precio_costo_field.value),
                    float(precio_venta_field.value),
                    int(stock_field.value),
                    int(stock_minimo_field.value),
                    int(categoria_dropdown.value) if categoria_dropdown.value else None,
                    int(proveedor_dropdown.value) if proveedor_dropdown.value else None,
                )
                
                dialog.open = False
                self.page.update()
                self.load_productos()
                
                self.show_snackbar("Producto actualizado exitosamente", ft.colors.GREEN)
            except Exception as ex:
                self.show_snackbar(f"Error: {str(ex)}", ft.colors.RED)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Editar Producto"),
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.ResponsiveRow([
                            ft.Container(codigo_field, col={"sm": 12, "md": 6}),
                            ft.Container(descripcion_field, col={"sm": 12, "md": 6}),
                        ]),
                        ft.ResponsiveRow([
                            ft.Container(precio_costo_field, col={"sm": 12, "md": 6}),
                            ft.Container(precio_venta_field, col={"sm": 12, "md": 6}),
                        ]),
                        ft.ResponsiveRow([
                            ft.Container(stock_field, col={"sm": 12, "md": 6}),
                            ft.Container(stock_minimo_field, col={"sm": 12, "md": 6}),
                        ]),
                        ft.ResponsiveRow([
                            ft.Container(categoria_dropdown, col={"sm": 12, "md": 6}),
                            ft.Container(proveedor_dropdown, col={"sm": 12, "md": 6}),
                        ]),
                    ],
                    scroll=ft.ScrollMode.AUTO,
                    tight=True,
                ),
                width=600,
                height=400,
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.close_dialog(dialog)),
                ft.ElevatedButton("Guardar", on_click=update_producto),
            ],
        )
        
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def delete_producto(self, producto_id):
        """Elimina (desactiva) un producto"""
        def confirm_delete(e):
            ProductoModel.delete(producto_id)
            dialog.open = False
            self.page.update()
            self.load_productos()
            self.show_snackbar("Producto eliminado exitosamente", ft.colors.GREEN)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Confirmar eliminación"),
            content=ft.Text("¿Está seguro de eliminar este producto?"),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.close_dialog(dialog)),
                ft.ElevatedButton("Eliminar", on_click=confirm_delete, bgcolor=ft.colors.RED),
            ],
        )
        
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def close_dialog(self, dialog):
        """Cierra un diálogo"""
        dialog.open = False
        self.page.update()
    
    def show_snackbar(self, message, color):
        """Muestra un snackbar con un mensaje"""
        self.page.snack_bar = ft.SnackBar(
            content=ft.Text(message),
            bgcolor=color,
        )
        self.page.snack_bar.open = True
        self.page.update()
    
    def build(self):
        """Construye la vista de inventario"""
        return ft.Column(
            [
                # Encabezado
                ft.Row(
                    [
                        ft.Text("Gestión de Inventario", size=28, weight=ft.FontWeight.BOLD),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=20),
                
                # Barra de acciones
                ft.Row(
                    [
                        self.search_field,
                        ft.ElevatedButton(
                            "Agregar Producto",
                            icon=ft.icons.ADD,
                            on_click=self.show_add_dialog,
                        ),
                        ft.ElevatedButton(
                            "Stock Bajo",
                            icon=ft.icons.WARNING,
                            on_click=lambda e: self.show_low_stock(),
                        ),
                    ],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                ft.Divider(height=10),
                
                # Tabla de productos
                ft.Container(
                    content=ft.Column(
                        [
                            self.productos_table,
                        ],
                        scroll=ft.ScrollMode.AUTO,
                    ),
                    expand=True,
                    border=ft.border.all(1, ft.colors.OUTLINE),
                    border_radius=8,
                    padding=10,
                ),
            ],
            expand=True,
            spacing=10,
        )
    
    def show_low_stock(self):
        """Muestra productos con stock bajo"""
        low_stock_productos = ProductoModel.get_low_stock()
        
        if not low_stock_productos:
            self.show_snackbar("No hay productos con stock bajo", ft.colors.BLUE)
            return
        
        self.productos = low_stock_productos
        self.update_table()
        self.show_snackbar(f"{len(low_stock_productos)} productos con stock bajo", ft.colors.ORANGE)