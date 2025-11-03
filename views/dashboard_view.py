"""
Vista del Dashboard Principal
Contiene el layout principal con navegación y vistas
"""
import flet as ft
from views.inventario_view import InventarioView
from views.ventas_view import VentasView
from views.taller_view import TallerView
from views.reportes_view import ReportesView
from views.usuarios_view import UsuariosView

class DashboardView:
    """Vista principal del dashboard con navegación"""
    
    def __init__(self, page: ft.Page, user, on_logout):
        super().__init__()
        self.page = page
        self.user = user
        self.on_logout = on_logout
        self.current_view = "home"
        
        # Contenedor principal donde se cargan las vistas
        self.content_area = ft.Container(
            expand=True,
            padding=20,
        )
        
        # Cargar vista inicial
        self.load_home_view()
    
    def create_app_bar(self):
        """Crea la barra superior de la aplicación"""
        return ft.AppBar(
            title=ft.Row(
                [
                    ft.Icon(ft.icons.TWO_WHEELER, size=28),
                    ft.Text("MotoShop System", size=20, weight=ft.FontWeight.BOLD),
                ],
                spacing=10,
            ),
            center_title=False,
            bgcolor=ft.colors.PRIMARY,
            actions=[
                # Usuario actual
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Icon(ft.icons.PERSON, size=20),
                            ft.Text(
                                f"{self.user['name']} {self.user['lastname']}",
                                size=14,
                                weight=ft.FontWeight.W_500,
                            ),
                            ft.Text(
                                f"({self.user['rol_tipo']})",
                                size=12,
                                italic=True,
                            ),
                        ],
                        spacing=5,
                    ),
                    padding=ft.padding.only(right=10),
                ),
                
                # Botón de tema
                ft.IconButton(
                    icon=ft.icons.BRIGHTNESS_6,
                    tooltip="Cambiar tema",
                    on_click=self.toggle_theme,
                ),
                
                # Botón de logout
                ft.IconButton(
                    icon=ft.icons.LOGOUT,
                    tooltip="Cerrar sesión",
                    on_click=self.handle_logout,
                ),
            ],
        )
    
    def create_navigation_rail(self):
        """Crea el menú de navegación lateral"""
        return ft.NavigationRail(
            selected_index=0,
            label_type=ft.NavigationRailLabelType.ALL,
            min_width=100,
            min_extended_width=200,
            group_alignment=-0.9,
            destinations=[
                ft.NavigationRailDestination(
                    icon=ft.icons.HOME_OUTLINED,
                    selected_icon=ft.icons.HOME,
                    label="Inicio",
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.INVENTORY_2_OUTLINED,
                    selected_icon=ft.icons.INVENTORY_2,
                    label="Inventario",
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.SHOPPING_CART_OUTLINED,
                    selected_icon=ft.icons.SHOPPING_CART,
                    label="Ventas",
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.BUILD_OUTLINED,
                    selected_icon=ft.icons.BUILD,
                    label="Taller",
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.BAR_CHART_OUTLINED,
                    selected_icon=ft.icons.BAR_CHART,
                    label="Reportes",
                ),
                ft.NavigationRailDestination(
                    icon=ft.icons.PEOPLE_OUTLINE,
                    selected_icon=ft.icons.PEOPLE,
                    label="Usuarios",
                ),
            ],
            on_change=self.handle_navigation,
        )
    
    def handle_navigation(self, e):
        """Maneja el cambio de navegación"""
        index = e.control.selected_index
        
        views_map = {
            0: self.load_home_view,
            1: self.load_inventario_view,
            2: self.load_ventas_view,
            3: self.load_taller_view,
            4: self.load_reportes_view,
            5: self.load_usuarios_view,
        }
        
        if index in views_map:
            views_map[index]()
    
    def load_home_view(self):
        """Carga la vista de inicio"""
        self.content_area.content = ft.Column(
            [
                ft.Text(
                    f"Bienvenido, {self.user['name']} {self.user['lastname']}",
                    size=32,
                    weight=ft.FontWeight.BOLD,
                ),
                ft.Text(
                    "Sistema de Gestión Integral para Tienda y Taller de Motos",
                    size=16,
                    color=ft.colors.SECONDARY,
                ),
                ft.Divider(height=40),
                
                # Cards con estadísticas
                ft.ResponsiveRow(
                    [
                        self.create_stat_card("Productos", "125", ft.icons.INVENTORY_2, ft.colors.BLUE),
                        self.create_stat_card("Ventas Hoy", "$45,280", ft.icons.ATTACH_MONEY, ft.colors.GREEN),
                        self.create_stat_card("Órdenes Taller", "8", ft.icons.BUILD, ft.colors.ORANGE),
                        self.create_stat_card("Stock Bajo", "12", ft.icons.WARNING, ft.colors.RED),
                    ],
                    spacing=20,
                ),
            ],
            scroll=ft.ScrollMode.AUTO,
        )
        self.content_area.update()
    
    def create_stat_card(self, title, value, icon, color):
        """Crea una tarjeta de estadística"""
        return ft.Container(
            content=ft.Card(
                content=ft.Container(
                    content=ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Icon(icon, size=40, color=color),
                                    ft.Column(
                                        [
                                            ft.Text(title, size=14, color=ft.colors.SECONDARY),
                                            ft.Text(value, size=24, weight=ft.FontWeight.BOLD),
                                        ],
                                        spacing=0,
                                    ),
                                ],
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            ),
                        ],
                    ),
                    padding=20,
                ),
                elevation=2,
            ),
            col={"sm": 12, "md": 6, "xl": 3},
        )
    
    def load_inventario_view(self):
        """Carga la vista de inventario"""
        self.content_area.content = InventarioView(self.page).build()
        self.content_area.update()
    
    def load_ventas_view(self):
        """Carga la vista de ventas"""
        self.content_area.content = VentasView(self.page, self.user).build()
        self.content_area.update()
    
    def load_taller_view(self):
        """Carga la vista de taller"""
        self.content_area.content = TallerView(self.page, self.user).build()
        self.content_area.update()
    
    def load_reportes_view(self):
        """Carga la vista de reportes"""
        self.content_area.content = ReportesView(self.page).build()
        self.content_area.update()
    
    def load_usuarios_view(self):
        """Carga la vista de usuarios"""
        self.content_area.content = UsuariosView(self.page).build()
        self.content_area.update()
    
    def toggle_theme(self, e):
        """Alterna entre tema claro y oscuro"""
        if self.page.theme_mode == ft.ThemeMode.LIGHT:
            self.page.theme_mode = ft.ThemeMode.DARK
        else:
            self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.update()
    
    def handle_logout(self, e):
        """Maneja el cierre de sesión"""
        self.on_logout()
    
    def build(self):
        """Construye el layout del dashboard"""
        return ft.Column(
            [
                self.create_app_bar(),
                ft.Row(
                    [
                        self.create_navigation_rail(),
                        ft.VerticalDivider(width=1),
                        self.content_area,
                    ],
                    expand=True,
                    spacing=0,
                ),
            ],
            spacing=0,
            expand=True,
        )