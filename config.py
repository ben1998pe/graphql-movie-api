"""
Configuración de la aplicación Flask
"""

import os

class Config:
    """Configuración base"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    DEBUG = True
    GRAPHQL_DEBUG = True

class DevelopmentConfig(Config):
    """Configuración para desarrollo"""
    DEBUG = True
    GRAPHQL_DEBUG = True

class ProductionConfig(Config):
    """Configuración para producción"""
    DEBUG = False
    GRAPHQL_DEBUG = False
    SECRET_KEY = os.environ.get('SECRET_KEY')

class TestingConfig(Config):
    """Configuración para testing"""
    TESTING = True
    DEBUG = True

# Configuración por defecto
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
