#!/usr/bin/env python3
"""
Script de inicio rápido para la API GraphQL de Películas
"""

import os
from app import app
from config import config

def main():
    """Función principal para ejecutar la aplicación"""
    # Obtener configuración del entorno
    config_name = os.environ.get('FLASK_ENV', 'development')
    
    # Aplicar configuración
    app.config.from_object(config[config_name])
    
    print("🎬 Iniciando API GraphQL de Películas...")
    print(f"🌍 Entorno: {config_name}")
    print("🚀 Servidor iniciado en: http://localhost:5000")
    print("📚 GraphiQL disponible en: http://localhost:5000/graphql")
    print("⏹️  Presiona Ctrl+C para detener el servidor")
    print("-" * 60)
    
    # Ejecutar la aplicación
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=app.config['DEBUG']
    )

if __name__ == '__main__':
    main()
