import flet as ft
from datetime import datetime, timedelta
from models.venta_model import VentaModel
from models.producto_model import ProductoModel
from models.usuario_model import UsuarioModel
from controllers.usuario_controller import UsuarioController

# ============ REPORTES VIEW ============
class ReportesView:
    """Vista para visualizar reportes y estadísticas"""
    
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.fecha_inicio = datetime.now() - timedelta(days=30)
        self.fecha_fin = datetime.now()
    
    def generar_reporte_ventas(self, e):
        """Genera reporte de ventas"""
        ventas = VentaModel.get_ventas_by_fecha(
            self.fecha_inicio.strftime("%Y-%m-%d"),
            self.fecha_fin.strftime("%Y-%m-%d")
        )
        
        total_ventas = sum(v['total'] for v in ventas)
        cantidad_ventas = len(ventas)
        promedio = total_ventas / cantidad_ventas if cantidad_ventas > 0 else 0
        
        self.show_snackbar(
            f"Ventas: {cantidad_ventas} | Total: ${total_ventas:.2f} | Promedio: ${promedio:.2f}",
            ft.colors.BLUE
        )
    
    def generar_reporte_stock(self, e):
        """Genera reporte de productos con stock bajo"""
        productos_bajo_stock = ProductoModel.get_low_stock()
        
        if productos_bajo_stock:
            mensaje = f"¡Alerta! {len(productos_bajo_stock)} productos con stock bajo"
            color = ft.colors.ORANGE
        else:
            mensaje = "Todos los productos tienen stock suficiente"
            color = ft.colors.GREEN
        
        self.show_snackbar(mensaje, color)
    
    def show_snackbar(self, message, color):
        """Muestra un snackbar"""
        self.page.snack_bar = ft.SnackBar(content=ft.Text(message), bgcolor=color)
        self.page.snack_bar.open = True
        self.page.update()
    
    def build(self):
        """Construye la vista de reportes"""
        return ft.Column(
            [
                ft.Text("Reportes y Estadísticas", size=28, weight=ft.FontWeight.BOLD),
                ft.Divider(height=30),
                
                ft.ResponsiveRow([
                    # Card Ventas
                    ft.Container(
                        content=ft.Card(
                            content=ft.Container(
                                content=ft.Column([
                                    ft.Icon(ft.icons.ATTACH_MONEY, size=50, color=ft.colors.GREEN),
                                    ft.Text("Reporte de Ventas", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Text("Análisis de ventas por período", size=12, color=ft.colors.SECONDARY),
                                    ft.ElevatedButton(
                                        "Generar Reporte",
                                        on_click=self.generar_reporte_ventas,
                                        icon=ft.icons.BAR_CHART,
                                    ),
                                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
                                padding=30,
                            ),
                            elevation=4,
                        ),
                        col={"sm": 12, "md": 6, "xl": 4},
                    ),
                    
                    # Card Stock
                    ft.Container(
                        content=ft.Card(
                            content=ft.Container(
                                content=ft.Column([
                                    ft.Icon(ft.icons.INVENTORY, size=50, color=ft.colors.ORANGE),
                                    ft.Text("Control de Stock", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Text("Productos con stock bajo", size=12, color=ft.colors.SECONDARY),
                                    ft.ElevatedButton(
                                        "Verificar Stock",
                                        on_click=self.generar_reporte_stock,
                                        icon=ft.icons.WARNING,
                                    ),
                                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
                                padding=30,
                            ),
                            elevation=4,
                        ),
                        col={"sm": 12, "md": 6, "xl": 4},
                    ),
                    
                    # Card Productos más vendidos
                    ft.Container(
                        content=ft.Card(
                            content=ft.Container(
                                content=ft.Column([
                                    ft.Icon(ft.icons.TRENDING_UP, size=50, color=ft.colors.BLUE),
                                    ft.Text("Productos Top", size=18, weight=ft.FontWeight.BOLD),
                                    ft.Text("Más vendidos del mes", size=12, color=ft.colors.SECONDARY),
                                    ft.ElevatedButton(
                                        "Ver Ranking",
                                        icon=ft.icons.STAR,
                                    ),
                                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
                                padding=30,
                            ),
                            elevation=4,
                        ),
                        col={"sm": 12, "md": 6, "xl": 4},
                    ),
                ], spacing=20),
                
                ft.Divider(height=30),
                
                ft.Container(
                    content=ft.Column([
                        ft.Text("Gráficos y Estadísticas Detalladas", size=20, weight=ft.FontWeight.BOLD),
                        ft.Text("Próximamente: Gráficos interactivos con visualización de datos", 
                               size=14, italic=True, color=ft.colors.SECONDARY),
                    ]),
                    padding=20,
                ),
            ],
            scroll=ft.ScrollMode.AUTO,
            expand=True,
        )