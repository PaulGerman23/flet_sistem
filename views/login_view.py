"""
Vista de Login
Pantalla de inicio de sesión con diseño moderno
"""
import flet as ft
from controllers.usuario_controller import UsuarioController

class LoginView:
    """Vista de autenticación del sistema"""
    
    def __init__(self, page: ft.Page, on_login_success):
        super().__init__()
        self.page = page
        self.on_login_success = on_login_success
        self.controller = UsuarioController()
        
        # Campos de entrada
        self.username_field = ft.TextField(
            label="Usuario",
            prefix_icon=ft.Icons.PERSON,
            border_radius=8,
            autofocus=True,
        )
        
        self.password_field = ft.TextField(
            label="Contraseña",
            prefix_icon=ft.Icons.LOCK,
            password=True,
            can_reveal_password=True,
            border_radius=8,
            on_submit=lambda e: self.handle_login(e)
        )
        
        # Mensaje de error
        self.error_message = ft.Text(
            "",
            color=ft.colors.ERROR,
            size=12,
            visible=False,
        )
        
        # Botón de login
        self.login_button = ft.ElevatedButton(
            "Iniciar Sesión",
            icon=ft.Icons.LOGIN,
            width=300,
            height=45,
            on_click=self.handle_login,
        )
        
        # Loading indicator
        self.loading = ft.ProgressRing(
            visible=False,
            width=20,
            height=20,
        )
    
    def handle_login(self, e):
        """Maneja el proceso de login"""
        # Obtener valores
        username = self.username_field.value
        password = self.password_field.value
        
        # Mostrar loading
        self.login_button.disabled = True
        self.loading.visible = True
        self.error_message.visible = False
        self.update()
        
        # Intentar login
        success, message, user = self.controller.login(username, password)
        
        if success:
            # Login exitoso
            self.on_login_success(user)
        else:
            # Error en login
            self.error_message.value = message
            self.error_message.visible = True
            self.login_button.disabled = False
            self.loading.visible = False
            self.update()
    
    def build(self):
        """Construye la interfaz de login"""
        return self.get_view()
    
    def get_view(self):
        """Retorna la vista de login"""
        return ft.Container(
            content=ft.Column(
                [
                    # Logo y título
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Icon(
                                    ft.Icons.TWO_WHEELER,
                                    size=80,
                                    color=ft.colors.PRIMARY,
                                ),
                                ft.Text(
                                    "MotoShop System",
                                    size=32,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Text(
                                    "Sistema de Gestión Integral",
                                    size=14,
                                    color=ft.colors.SECONDARY,
                                ),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=5,
                        ),
                        margin=ft.margin.only(bottom=40),
                    ),
                    
                    # Card de login
                    ft.Card(
                        content=ft.Container(
                            content=ft.Column(
                                [
                                    ft.Text(
                                        "Iniciar Sesión",
                                        size=24,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Divider(height=20),
                                    
                                    # Campos de entrada
                                    self.username_field,
                                    self.password_field,
                                    
                                    # Mensaje de error
                                    self.error_message,
                                    
                                    # Botón de login con loading
                                    ft.Row(
                                        [
                                            self.login_button,
                                            self.loading,
                                        ],
                                        alignment=ft.MainAxisAlignment.CENTER,
                                        spacing=10,
                                    ),
                                    
                                    # Información adicional
                                    ft.Container(
                                        content=ft.Text(
                                            "Usuario por defecto: admin | Contraseña: admin123",
                                            size=11,
                                            color=ft.colors.SECONDARY,
                                            text_align=ft.TextAlign.CENTER,
                                        ),
                                        margin=ft.margin.only(top=20),
                                    ),
                                ],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=15,
                            ),
                            padding=40,
                            width=400,
                        ),
                        elevation=8,
                    ),
                    
                    # Footer
                    ft.Container(
                        content=ft.Text(
                            "© 2025 MotoShop System - Todos los derechos reservados",
                            size=11,
                            color=ft.colors.SECONDARY,
                        ),
                        margin=ft.margin.only(top=30),
                    ),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=0,
            ),
            gradient=ft.LinearGradient(
                begin=ft.alignment.top_left,
                end=ft.alignment.bottom_right,
                colors=[
                    ft.colors.BLUE_50,
                    ft.colors.BLUE_100,
                ],
            ),
            expand=True,
        )