"""
MotoShop System - Aplicación Principal
Sistema de Gestión Integral para Tienda y Taller de Motos
"""
import flet as ft
from database.init_db import init_database
from views.login_view import LoginView
from views.dashboard_view import DashboardView
from assets.styles.theme import Theme

class MotoShopApp:
    """Clase principal de la aplicación"""
    
    def __init__(self, page: ft.Page):
        self.page = page
        self.current_user = None
        self.setup_page()
        self.init_app()
    
    def setup_page(self):
        """Configura las propiedades iniciales de la página"""
        self.page.title = "MotoShop System"
        self.page.window_width = 1400
        self.page.window_height = 900
        self.page.window_min_width = 1200
        self.page.window_min_height = 700
        self.page.padding = 0
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.theme = Theme.get_light_theme()
        self.page.dark_theme = Theme.get_dark_theme()
    
    def init_app(self):
        """Inicializa la base de datos y muestra el login"""
        try:
            # Inicializar base de datos
            init_database()
            
            # Mostrar pantalla de login
            self.show_login()
            
        except Exception as e:
            print(f"Error inicializando la aplicación: {e}")
            self.page.snack_bar = ft.SnackBar(
                content=ft.Text(f"Error: {str(e)}"),
                bgcolor=ft.Colors.ERROR,
            )
            self.page.snack_bar.open = True
            self.page.update()
    
    def show_login(self):
        """Muestra la pantalla de login"""
        self.page.controls.clear()
        login_view = LoginView(self.page, self.on_login_success)
        self.page.add(login_view.build())
        self.page.update()
    
    def on_login_success(self, user):
        """Callback cuando el login es exitoso"""
        self.current_user = user
        self.show_dashboard()
    
    def show_dashboard(self):
        """Muestra el dashboard principal"""
        self.page.controls.clear()
        dashboard = DashboardView(self.page, self.current_user, self.on_logout)
        self.page.add(dashboard)
        self.page.update()
    
    def on_logout(self):
        """Callback cuando el usuario cierra sesión"""
        self.current_user = None
        self.show_login()
    
    def toggle_theme(self):
        """Alterna entre tema claro y oscuro"""
        if self.page.theme_mode == ft.ThemeMode.LIGHT:
            self.page.theme_mode = ft.ThemeMode.DARK
        else:
            self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.update()

def main(page: ft.Page):
    """Función principal que inicia la aplicación"""
    app = MotoShopApp(page)

if __name__ == "__main__":
    # Iniciar la aplicación con Flet
    ft.app(target=main)