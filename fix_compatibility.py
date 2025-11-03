#!/usr/bin/env python
"""
Script para corregir la compatibilidad con versiones de Flet
Reemplaza ft.UserControl por clases normales
"""

import os
import re

def fix_file(filepath, class_name):
    """Corrige un archivo de vista"""
    if not os.path.exists(filepath):
        print(f"⚠️  Archivo no encontrado: {filepath}")
        return False
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Reemplazar la herencia de UserControl
    old_pattern = f"class {class_name}(ft.UserControl):"
    new_pattern = f"class {class_name}:"
    
    if old_pattern in content:
        content = content.replace(old_pattern, new_pattern)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"✅ Corregido: {filepath}")
        return True
    else:
        print(f"ℹ️  Ya está correcto: {filepath}")
        return True

def main():
    print("🔧 Iniciando corrección de compatibilidad con Flet...\n")
    
    # Lista de archivos a corregir
    files_to_fix = [
        ('views/login_view.py', 'LoginView'),
        ('views/dashboard_view.py', 'DashboardView'),
        ('views/inventario_view.py', 'InventarioView'),
        ('views/ventas_view.py', 'VentasView'),
        ('views/taller_view.py', 'TallerView'),
        ('views/reportes_view.py', 'ReportesView'),
        ('views/usuarios_view.py', 'UsuariosView'),
    ]
    
    success_count = 0
    for filepath, class_name in files_to_fix:
        if fix_file(filepath, class_name):
            success_count += 1
    
    print(f"\n✅ Corrección completada: {success_count}/{len(files_to_fix)} archivos")
    
    # Verificar si reportes y usuarios están en el mismo archivo
    combined_file = 'views/reportes_usuarios_views.py'
    if os.path.exists(combined_file):
        print(f"\nℹ️  Nota: {combined_file} contiene múltiples vistas")
        fix_file(combined_file, 'ReportesView')
        fix_file(combined_file, 'UsuariosView')
    
    print("\n🎉 ¡Listo! Ahora ejecuta: python main.py")

if __name__ == "__main__":
    main()
