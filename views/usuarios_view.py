import flet as ft
from datetime import datetime, timedelta
from models.venta_model import VentaModel
from models.producto_model import ProductoModel
from models.usuario_model import UsuarioModel
from controllers.usuario_controller import UsuarioController 
#============ USUARIOS VIEW ============
class UsuariosView:
    """Vista para gestionar usuarios del sistema"""
    
    def __init__(self, page: ft.Page):
        super().__init__()
        self.page = page
        self.controller = UsuarioController()
        self.usuarios = []
        self.roles = []
        
        # Tabla de usuarios
        self.usuarios_table = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Nombre")),
                ft.DataColumn(ft.Text("DNI")),
                ft.DataColumn(ft.Text("Usuario")),
                ft.DataColumn(ft.Text("Email")),
                ft.DataColumn(ft.Text("Rol")),
                ft.DataColumn(ft.Text("Estado")),
                ft.DataColumn(ft.Text("Acciones")),
            ],
            rows=[],
        )
        
        self.load_usuarios()
        self.load_roles()
    
    def load_usuarios(self):
        """Carga todos los usuarios"""
        success, message, usuarios = self.controller.get_all_users()
        if success:
            self.usuarios = usuarios
            self.update_table()
    
    def load_roles(self):
        """Carga todos los roles"""
        success, message, roles = self.controller.get_roles()
        if success:
            self.roles = roles
    
    def update_table(self):
        """Actualiza la tabla de usuarios"""
        self.usuarios_table.rows.clear()
        
        for usuario in self.usuarios:
            estado_text = "Activo" if usuario['status'] == 1 else "Inactivo"
            estado_color = ft.colors.GREEN if usuario['status'] == 1 else ft.colors.RED
            
            self.usuarios_table.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(f"{usuario['name']} {usuario['lastname']}")),
                        ft.DataCell(ft.Text(usuario['dni'])),
                        ft.DataCell(ft.Text(usuario['username'])),
                        ft.DataCell(ft.Text(usuario['email'])),
                        ft.DataCell(ft.Text(usuario['rol_tipo'])),
                        ft.DataCell(ft.Text(estado_text, color=estado_color)),
                        ft.DataCell(
                            ft.Row([
                                ft.IconButton(
                                    icon=ft.icons.EDIT,
                                    tooltip="Editar",
                                    on_click=lambda e, u=usuario: self.show_edit_dialog(u),
                                    icon_color=ft.colors.BLUE,
                                ),
                                ft.IconButton(
                                    icon=ft.icons.DELETE,
                                    tooltip="Desactivar",
                                    on_click=lambda e, u=usuario: self.desactivar_usuario(u['id']),
                                    icon_color=ft.colors.RED,
                                ),
                            ], spacing=0)
                        ),
                    ]
                )
            )
        
        self.update()
    
    def show_add_dialog(self, e):
        """Muestra diálogo para agregar usuario"""
        name_field = ft.TextField(label="Nombre")
        lastname_field = ft.TextField(label="Apellido")
        dni_field = ft.TextField(label="DNI")
        username_field = ft.TextField(label="Usuario")
        password_field = ft.TextField(label="Contraseña", password=True)
        email_field = ft.TextField(label="Email")
        phone_field = ft.TextField(label="Teléfono")
        address_field = ft.TextField(label="Dirección")
        
        rol_dropdown = ft.Dropdown(
            label="Rol",
            options=[ft.dropdown.Option(str(r['id']), r['tipo']) for r in self.roles],
        )
        
        def save_usuario(e):
            success, message, user_id = self.controller.create_user(
                name_field.value,
                lastname_field.value,
                dni_field.value,
                username_field.value,
                password_field.value,
                email_field.value,
                phone_field.value,
                address_field.value,
                int(rol_dropdown.value),
            )
            
            if success:
                dialog.open = False
                self.page.update()
                self.load_usuarios()
                self.show_snackbar(message, ft.colors.GREEN)
            else:
                self.show_snackbar(message, ft.colors.RED)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Agregar Usuario"),
            content=ft.Container(
                content=ft.Column([
                    ft.ResponsiveRow([
                        ft.Container(name_field, col=6),
                        ft.Container(lastname_field, col=6),
                    ]),
                    ft.ResponsiveRow([
                        ft.Container(dni_field, col=6),
                        ft.Container(username_field, col=6),
                    ]),
                    password_field,
                    email_field,
                    ft.ResponsiveRow([
                        ft.Container(phone_field, col=6),
                        ft.Container(rol_dropdown, col=6),
                    ]),
                    address_field,
                ], tight=True, scroll=ft.ScrollMode.AUTO),
                width=600,
                height=450,
            ),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.close_dialog(dialog)),
                ft.ElevatedButton("Guardar", on_click=save_usuario),
            ],
        )
        
        self.page.dialog = dialog
        dialog.open = True
        self.page.update()
    
    def show_edit_dialog(self, usuario):
        """Muestra diálogo para editar usuario (similar a add pero sin password)"""
        self.show_snackbar("Función de edición en desarrollo", ft.colors.BLUE)
    
    def desactivar_usuario(self, user_id):
        """Desactiva un usuario"""
        def confirm(e):
            success, message, _ = self.controller.delete_user(user_id)
            dialog.open = False
            self.page.update()
            
            if success:
                self.load_usuarios()
                self.show_snackbar(message, ft.colors.GREEN)
            else:
                self.show_snackbar(message, ft.colors.RED)
        
        dialog = ft.AlertDialog(
            title=ft.Text("Confirmar desactivación"),
            content=ft.Text("¿Está seguro de desactivar este usuario?"),
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: self.close_dialog(dialog)),
                ft.ElevatedButton("Desactivar", on_click=confirm, bgcolor=ft.colors.RED),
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
        """Construye la vista de usuarios"""
        return ft.Column(
            [
                ft.Row([
                    ft.Text("Gestión de Usuarios", size=28, weight=ft.FontWeight.BOLD),
                    ft.ElevatedButton(
                        "Agregar Usuario",
                        icon=ft.icons.PERSON_ADD,
                        on_click=self.show_add_dialog,
                    ),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                
                ft.Divider(height=20),
                
                ft.Container(
                    content=ft.Column([
                        self.usuarios_table,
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