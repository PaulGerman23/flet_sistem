"""
Vista de Taller
Gestión de órdenes de trabajo y servicios
"""
import flet as ft
from datetime import datetime
from models.taller_model import TallerModel, MotoModel, ServicioModel
from models.cliente_model import ClienteModel

class TallerView:
    """Vista para gestionar el taller mecánico"""
    
    def __init__(self, page: ft.Page, user):
        super().__init__()
        self.page = page
        self.user = user
        self.ordenes = []
        
        # Tabla de órdenes
        self.ordenes_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("ID")),
                ft.DataColumn(ft.Text("Cliente")),
                ft.DataColumn(ft.Text("Moto")),
                ft.DataColumn(ft.Text("Fecha Ingreso")),
                ft.DataColumn(ft.Text("Estado")),
                ft.DataColumn(ft.Text("Total")),
                ft.DataColumn(ft.Text("Acciones")),
            ],
            rows=[],
        )
        
        self.load_ordenes()
    
    def load_ordenes(self):
        """Carga todas las órdenes de taller"""
        self.ordenes = TallerModel.get_all_ordenes()
        self.update_table()
    
    def update_table(self):
        """Actualiza la tabla de órdenes"""
        self.ordenes_table.rows.clear()
        
        for orden in self.ordenes:
            # Color según estado
            estado_colors = {
                'pendiente': ft.colors.ORANGE,
                'en_proceso': ft.colors.BLUE,
                'finalizado': ft.colors.GREEN,
                'cancelado': ft.colors.RED,
            }
            
            self.ordenes_table.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(str(orden['id']))),
                        ft.DataCell(ft.Text(orden.get('cliente_nombre', 'N/A'))),
                        ft.DataCell(ft.Text(orden.get('patente', 'N/A'))),
                        ft.DataCell(ft.Text(orden['fecha_ingreso'][:10])),
                        ft.DataCell(
                            ft.Container(
                                content=ft.Text(
                                    orden['estado_orden'],
                                    color=ft.colors.WHITE,
                                    size=12,
                                ),
                                bgcolor=estado_colors.get(orden['estado_orden'], ft.colors.GREY),
                                padding=5,
                                border_radius=5,
                            )
                        ),
                        ft.DataCell(ft.Text(f"${orden['total']:.2f}")),
                        ft.DataCell(
                            ft.Row([
                                ft.IconButton(
                                    icon=ft.icons.VISIBILITY,
                                    tooltip="Ver detalles",
                                    on_click=lambda e, o=orden: self.ver_detalle_orden(o),
                                ),
                                ft.IconButton(
                                    icon=ft.icons.EDIT,
                                    tooltip="Editar",
                                    on_click=lambda e, o=orden: self.editar_orden(o),
                                ),
                            ], spacing=0)
                        ),
                    ]
                )
            )
        
        self.update()
    
    def show_nueva_orden_dialog(self, e):
        """Muestra diálogo para crear nueva orden"""
        clientes = ClienteModel.get_all()
        motos = MotoModel.get_all()
        
        cliente_dropdown = ft.Dropdown(
            label="Cliente",
            options=[ft.dropdown.Option(str(c['id']), f"{c['nombre']} {c['apellido']}") for c in clientes],
        )
        
        moto_dropdown = ft.Dropdown(
            label="Moto",
            options=[ft.dropdown.Option(str(m['id']), f"{m['patente']} - {m['marca']} {m['modelo']}") for m in motos],
        )
        
        diagnostico_field = ft.TextField(
            label="Diagnóstico",
            multiline=True,
            min_lines=3,
            max_lines=5,
        )
        
        observaciones_field = ft.TextField(
            label="Observaciones",
            multiline=True,
            min_lines=2,
        )
        
        def guardar_orden(e):
            try:
                orden_id = TallerModel.create_orden(
                    moto_id=int(moto_dropdown.value),
                    mecanico_id=self.user['id'],
                    fecha_ingreso=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    diagnostico=diagnostico_field.value,
                    observaciones=observaciones_field.value,
                )
                
                dialog.open = False
                self.page.update()
                self.load_ordenes()
                
                self.show_snackbar("Orden creada exitosamente", ft.colors.GREEN)
            except Exception as ex:
                self.show_snackbar(f"Error: {str(ex)}", ft.colors.RED)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Nueva Orden de Taller"),
            content=ft.Container(
                content=ft.Column([
                    cliente_dropdown,
                    moto_dropdown,
                    diagnostico_field,
                    observaciones_field,
                ], tight=True, scroll=ft.ScrollMode.AUTO),
                width=500,
                height=400,
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.close_dialog(dialog)),
                ft.ElevatedButton("Guardar", on_click=guardar_orden),
            ],
        )
        
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def ver_detalle_orden(self, orden):
        """Muestra los detalles de una orden"""
        detalles = TallerModel.get_orden_by_id(orden['id'])
        
        servicios_text = "\n".join([
            f"• {s['servicio_nombre']}: ${s['subtotal']:.2f}"
            for s in detalles.get('servicios', [])
        ])
        
        repuestos_text = "\n".join([
            f"• {r['producto_descripcion']} (x{r['cantidad']}): ${r['subtotal']:.2f}"
            for r in detalles.get('repuestos', [])
        ])
        
        dialog = ft.AlertDialog(
            title=ft.Text(f"Orden #{orden['id']}"),
            content=ft.Container(
                content=ft.Column([
                    ft.Text(f"Cliente: {orden.get('cliente_nombre', 'N/A')}", weight=ft.FontWeight.BOLD),
                    ft.Text(f"Moto: {orden.get('patente', 'N/A')}"),
                    ft.Text(f"Estado: {orden['estado_orden']}"),
                    ft.Divider(),
                    ft.Text("Diagnóstico:", weight=ft.FontWeight.BOLD),
                    ft.Text(orden.get('diagnostico', 'Sin diagnóstico')),
                    ft.Divider(),
                    ft.Text("Servicios:", weight=ft.FontWeight.BOLD),
                    ft.Text(servicios_text or "Sin servicios"),
                    ft.Divider(),
                    ft.Text("Repuestos:", weight=ft.FontWeight.BOLD),
                    ft.Text(repuestos_text or "Sin repuestos"),
                    ft.Divider(),
                    ft.Text(f"Total: ${orden['total']:.2f}", size=18, weight=ft.FontWeight.BOLD),
                ], scroll=ft.ScrollMode.AUTO, tight=True),
                width=500,
                height=400,
            ),
            actions=[
                ft.TextButton("Cerrar", on_click=lambda e: self.close_dialog(dialog)),
            ],
        )
        
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def editar_orden(self, orden):
        """Permite editar el estado de una orden"""
        estado_dropdown = ft.Dropdown(
            label="Estado",
            value=orden['estado_orden'],
            options=[
                ft.dropdown.Option("pendiente", "Pendiente"),
                ft.dropdown.Option("en_proceso", "En Proceso"),
                ft.dropdown.Option("finalizado", "Finalizado"),
                ft.dropdown.Option("cancelado", "Cancelado"),
            ],
        )
        
        def actualizar_estado(e):
            TallerModel.update_estado_orden(orden['id'], estado_dropdown.value)
            dialog.open = False
            self.page.update()
            self.load_ordenes()
            self.show_snackbar("Estado actualizado", ft.colors.GREEN)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Actualizar Estado"),
            content=estado_dropdown,
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.close_dialog(dialog)),
                ft.ElevatedButton("Actualizar", on_click=actualizar_estado),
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
        """Muestra un snackbar"""
        self.page.snack_bar = ft.SnackBar(content=ft.Text(message), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()
    
    def build(self):
        """Construye la vista del taller"""
        return ft.Column(
            [
                ft.Row([
                    ft.Text("Gestión de Taller", size=28, weight=ft.FontWeight.BOLD),
                    ft.ElevatedButton(
                        "Nueva Orden",
                        icon=ft.icons.ADD,
                        on_click=self.show_nueva_orden_dialog,
                    ),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                
                ft.Divider(height=20),
                
                ft.Container(
                    content=ft.Column([
                        self.ordenes_table,
                    ], scroll=ft.ScrollMode.AUTO),
                    border=ft.border.all(1, ft.colors.OUTLINE),
                    border_radius=8,
                    padding=10,
                    expand=True,
                ),
            ],
            expand=True,
            spacing=10,
        )