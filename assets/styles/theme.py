"""
Configuración de tema y estilos del sistema
Basado en Material Design 3
"""
import flet as ft

class Theme:
    """Clase para gestionar los temas de la aplicación"""
    
    # Colores principales - Modo Claro
    PRIMARY_LIGHT = "#1976D2"  # Azul Material
    SECONDARY_LIGHT = "#424242"  # Gris oscuro
    BACKGROUND_LIGHT = "#F5F5F5"  # Gris muy claro
    SURFACE_LIGHT = "#FFFFFF"  # Blanco
    ERROR_LIGHT = "#D32F2F"  # Rojo
    SUCCESS_LIGHT = "#388E3C"  # Verde
    WARNING_LIGHT = "#F57C00"  # Naranja
    TEXT_PRIMARY_LIGHT = "#212121"  # Texto principal
    TEXT_SECONDARY_LIGHT = "#757575"  # Texto secundario
    
    # Colores principales - Modo Oscuro
    PRIMARY_DARK = "#90CAF9"  # Azul claro
    SECONDARY_DARK = "#424242"  # Gris
    BACKGROUND_DARK = "#121212"  # Negro carbón
    SURFACE_DARK = "#1E1E1E"  # Gris muy oscuro
    ERROR_DARK = "#EF5350"  # Rojo claro
    SUCCESS_DARK = "#66BB6A"  # Verde claro
    WARNING_DARK = "#FFA726"  # Naranja claro
    TEXT_PRIMARY_DARK = "#FFFFFF"  # Blanco
    TEXT_SECONDARY_DARK = "#B0B0B0"  # Gris claro
    
    # Fuentes
    FONT_FAMILY = "Inter"
    
    # Tamaños de fuente
    FONT_SIZE_SMALL = 12
    FONT_SIZE_MEDIUM = 14
    FONT_SIZE_LARGE = 16
    FONT_SIZE_TITLE = 20
    FONT_SIZE_HEADING = 24
    
    # Espaciado
    PADDING_SMALL = 8
    PADDING_MEDIUM = 16
    PADDING_LARGE = 24
    PADDING_XLARGE = 32
    
    # Border radius
    BORDER_RADIUS_SMALL = 4
    BORDER_RADIUS_MEDIUM = 8
    BORDER_RADIUS_LARGE = 12
    BORDER_RADIUS_XLARGE = 16
    
    # Elevación (sombras)
    ELEVATION_LOW = 2
    ELEVATION_MEDIUM = 4
    ELEVATION_HIGH = 8
    
    @staticmethod
    def get_light_theme():
        """Retorna el tema claro de Material Design 3"""
        return ft.Theme(
            color_scheme=ft.ColorScheme(
                primary=Theme.PRIMARY_LIGHT,
                secondary=Theme.SECONDARY_LIGHT,
                background=Theme.BACKGROUND_LIGHT,
                surface=Theme.SURFACE_LIGHT,
                error=Theme.ERROR_LIGHT,
                on_primary="#FFFFFF",
                on_secondary="#FFFFFF",
                on_background=Theme.TEXT_PRIMARY_LIGHT,
                on_surface=Theme.TEXT_PRIMARY_LIGHT,
                on_error="#FFFFFF",
            ),
            font_family=Theme.FONT_FAMILY,
        )
    
    @staticmethod
    def get_dark_theme():
        """Retorna el tema oscuro de Material Design 3"""
        return ft.Theme(
            color_scheme=ft.ColorScheme(
                primary=Theme.PRIMARY_DARK,
                secondary=Theme.SECONDARY_DARK,
                background=Theme.BACKGROUND_DARK,
                surface=Theme.SURFACE_DARK,
                error=Theme.ERROR_DARK,
                on_primary="#000000",
                on_secondary="#FFFFFF",
                on_background=Theme.TEXT_PRIMARY_DARK,
                on_surface=Theme.TEXT_PRIMARY_DARK,
                on_error="#000000",
            ),
            font_family=Theme.FONT_FAMILY,
        )
    
    @staticmethod
    def get_card_style(is_dark=False):
        """Retorna el estilo para tarjetas"""
        return {
            "bgcolor": Theme.SURFACE_DARK if is_dark else Theme.SURFACE_LIGHT,
            "border_radius": Theme.BORDER_RADIUS_MEDIUM,
            "padding": Theme.PADDING_MEDIUM,
            "elevation": Theme.ELEVATION_LOW,
        }
    
    @staticmethod
    def get_button_style(is_dark=False, variant="filled"):
        """Retorna el estilo para botones"""
        styles = {
            "filled": {
                "bgcolor": Theme.PRIMARY_DARK if is_dark else Theme.PRIMARY_LIGHT,
                "color": "#000000" if is_dark else "#FFFFFF",
            },
            "outlined": {
                "bgcolor": "transparent",
                "color": Theme.PRIMARY_DARK if is_dark else Theme.PRIMARY_LIGHT,
            },
            "text": {
                "bgcolor": "transparent",
                "color": Theme.PRIMARY_DARK if is_dark else Theme.PRIMARY_LIGHT,
            }
        }
        return styles.get(variant, styles["filled"])
    
    @staticmethod
    def get_input_style(is_dark=False):
        """Retorna el estilo para campos de texto"""
        return {
            "bgcolor": Theme.SURFACE_DARK if is_dark else "#FAFAFA",
            "border_color": Theme.TEXT_SECONDARY_DARK if is_dark else Theme.TEXT_SECONDARY_LIGHT,
            "focused_border_color": Theme.PRIMARY_DARK if is_dark else Theme.PRIMARY_LIGHT,
            "color": Theme.TEXT_PRIMARY_DARK if is_dark else Theme.TEXT_PRIMARY_LIGHT,
            "border_radius": Theme.BORDER_RADIUS_SMALL,
        }

# Instancia global del tema
theme = Theme()