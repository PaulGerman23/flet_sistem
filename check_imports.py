#!/usr/bin/env python
"""Script para verificar las importaciones"""

import sys
import os

print("🔍 Verificando estructura del proyecto...\n")

# Verificar carpetas
folders = ['database', 'models', 'controllers', 'views', 'assets', 'assets/styles']
for folder in folders:
    exists = os.path.isdir(folder)
    init_exists = os.path.isfile(f"{folder}/__init__.py")
    print(f"{'✅' if exists else '❌'} Carpeta: {folder}")
    print(f"{'✅' if init_exists else '❌'}   __init__.py")

print("\n🔍 Intentando importar módulos...\n")

# Intentar importaciones
try:
    from database.connection import db
    print("✅ database.connection.db")
except Exception as e:
    print(f"❌ database.connection: {e}")

try:
    from models.usuario_model import UsuarioModel
    print("✅ models.usuario_model.UsuarioModel")
except Exception as e:
    print(f"❌ models.usuario_model: {e}")

try:
    from controllers.usuario_controller import UsuarioController
    print("✅ controllers.usuario_controller.UsuarioController")
except Exception as e:
    print(f"❌ controllers.usuario_controller: {e}")

try:
    from views.login_view import LoginView
    print("✅ views.login_view.LoginView")
except Exception as e:
    print(f"❌ views.login_view: {e}")

print("\n✅ Diagnóstico completado")